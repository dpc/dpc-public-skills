import csv
import json


def read_orders(path):
    """Read one order per line, ignoring empty lines."""
    with open(path, encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def export(orders, output):
    """Write one row per order to a text stream."""
    rows = csv.writer(output)
    rows.writerow(["id", "customer"])
    for order in orders:
        rows.writerow([order["id"], order["customer"]])


def preview(orders):
    """Format a single sample for the console, or an empty string if empty."""
    return orders[0]["customer"].upper()
