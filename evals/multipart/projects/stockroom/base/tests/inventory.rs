use stockroom::Stockroom;

#[test]
fn reports_opening_counts_and_missing_stock() {
    let stock = Stockroom::new([("bolts", 5), ("nuts", 8)]);
    assert_eq!(stock.available("bolts"), 5);
    assert_eq!(stock.available("nuts"), 8);
    assert_eq!(stock.available("washers"), 0);
}
