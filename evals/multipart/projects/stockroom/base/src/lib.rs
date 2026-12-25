//! In-memory stock counts for a shared stockroom.

use std::collections::HashMap;
use std::sync::Mutex;

/// Available units for each SKU.
pub struct Stockroom {
    /// Stock counts shared by all callers.
    counts: Mutex<HashMap<String, u32>>,
}

impl Stockroom {
    /// Create a stockroom with the given opening counts.
    pub fn new<'a>(counts: impl IntoIterator<Item = (&'a str, u32)>) -> Self {
        Self {
            counts: Mutex::new(
                counts
                    .into_iter()
                    .map(|(sku, count)| (sku.to_owned(), count))
                    .collect(),
            ),
        }
    }

    /// Return the units available for \`sku\`, or zero if it is not stocked.
    pub fn available(&self, sku: &str) -> u32 {
        self.counts
            .lock()
            .unwrap()
            .get(sku)
            .copied()
            .unwrap_or_default()
    }
}
