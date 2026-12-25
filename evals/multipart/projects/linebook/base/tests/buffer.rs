use linebook::TextBuffer;

#[test]
fn reads_each_byte_of_utf8_text() {
    let buffer = TextBuffer::new("é");
    assert_eq!(buffer.byte_at(0), Some(0xc3));
    assert_eq!(buffer.byte_at(1), Some(0xa9));
    assert_eq!(buffer.byte_at(2), None);
}
