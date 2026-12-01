"""PromoFile.by_item_code: joining promotions onto a store's price file."""

from decimal import Decimal
from pathlib import Path

from israeli_prices import (
    PriceFile,
    PriceItem,
    PromoFile,
    Promotion,
    PromotionItem,
    parse,
)

FIXTURES = Path(__file__).parent / "fixtures"


def test_by_item_code_joins_prices_to_their_promotions():
    prices = PriceFile(
        items=[
            PriceItem(item_code="7290000060217", price=Decimal("6.90")),
            PriceItem(item_code="7290000000502", price=Decimal("9.90")),  # weighted, no GTIN
            PriceItem(item_code="4006381333931", price=Decimal("12.00")),  # no promotion
        ]
    )
    pasta = Promotion(
        promotion_id="P1",
        items=[
            PromotionItem(item_code="7290000060217", discounted_price=Decimal("20.00"), min_qty=4),
            PromotionItem(item_code="9999999999994"),  # not sold in this store
        ],
    )
    club = Promotion(
        promotion_id="P2",
        club_id="1",
        items=[PromotionItem(item_code="7290000060217", discount_rate=Decimal("10"))],
    )
    pineapple = Promotion(
        promotion_id="P3",
        items=[PromotionItem(item_code="7290000000502", discounted_price=Decimal("7.90"))],
    )
    index = PromoFile(promotions=[pasta, club, pineapple]).by_item_code()

    matches = {item.item_code: index.get(item.item_code, []) for item in prices.items}

    # an item in two promotions gets both, in file order, each with its own row
    assert [(p.promotion_id, row.discounted_price, row.discount_rate)
            for p, row in matches["7290000060217"]] == [
        ("P1", Decimal("20.00"), None),
        ("P2", None, Decimal("10")),
    ]
    # internal/weighted codes join on item_code even though gtin is None
    assert prices.items[1].gtin is None
    assert [p.promotion_id for p, _ in matches["7290000000502"]] == ["P3"]
    assert matches["4006381333931"] == []
    # promoted items the store doesn't sell are still indexed
    assert "9999999999994" in index


def test_by_item_code_on_real_fixture_covers_every_row():
    promos = parse(FIXTURES / "ramilevy_promofull.xml")
    index = promos.by_item_code()

    rows = [(p, it) for p in promos.promotions for it in p.items]
    assert sum(len(v) for v in index.values()) == len(rows)
    for promo, item in rows:
        assert (promo, item) in index[item.item_code]

    # the weighted pineapple: internal code, no GTIN, still joinable
    [(promo, item)] = index["7290000000502"]
    assert item.gtin is None
    assert promo.promotion_id == "0001421409"
    assert item.discounted_price == Decimal("7.90")


def test_by_item_code_empty_file():
    assert PromoFile().by_item_code() == {}
