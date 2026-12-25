use spool::{Queue, Ticket};

#[test]
fn runs_oldest_first() {
    let mut queue = Queue::default();
    queue.push(Ticket(4));
    queue.push(Ticket(2));
    assert_eq!(queue.pop(), Some(Ticket(4)));
    assert_eq!(queue.pop(), Some(Ticket(2)));
    assert_eq!(queue.pop(), None);
}
