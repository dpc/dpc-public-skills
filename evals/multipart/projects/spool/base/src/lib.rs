//! A single worker's FIFO retry queue.

use std::collections::VecDeque;

/// Stable ticket issued by the dispatcher.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct Ticket(pub u64);

/// Jobs waiting to run, oldest first.
#[derive(Default)]
pub struct Queue {
    pending: VecDeque<Ticket>,
}

impl Queue {
    /// Schedule another attempt, including duplicate tickets.
    pub fn push(&mut self, ticket: Ticket) {
        self.pending.push_back(ticket);
    }

    /// Take the oldest pending job.
    pub fn pop(&mut self) -> Option<Ticket> {
        self.pending.pop_front()
    }

    /// Inspect the next job. Panics if the worker is idle.
    pub fn peek(&self) -> Ticket {
        self.pending[0]
    }
}
