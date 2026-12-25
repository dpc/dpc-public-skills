//! Read-only access to a UTF-8 text buffer.

/// A text buffer addressed by byte offset.
pub struct TextBuffer {
    /// The complete UTF-8 text.
    text: String,
}

impl TextBuffer {
    /// Create a buffer from UTF-8 text.
    pub fn new(text: impl Into<String>) -> Self {
        Self { text: text.into() }
    }

    /// Return the byte at \`offset\`, or \`None\` if the offset is outside the text.
    pub fn byte_at(&self, offset: usize) -> Option<u8> {
        self.text.as_bytes().get(offset).copied()
    }
}
