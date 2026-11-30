"""Fake hardware adapters for development and testing."""
from __future__ import annotations

import threading
import time
from collections.abc import Callable
from decimal import Decimal

from app.hardware.interfaces import (
    BarcodeScanner,
    CashDrawer,
    KitchenPrinter,
    KitchenTicketData,
    PaymentTerminal,
    ReceiptData,
    ReceiptPrinter,
)


class FakeReceiptPrinter(ReceiptPrinter):
    """In-memory receipt printer for development."""

    def __init__(self):
        self._last_receipt: ReceiptData | None = None
        self._printed_receipts: list[ReceiptData] = []
        self._available = True

    def print_receipt(self, data: ReceiptData) -> bool:
        self._last_receipt = data
        self._printed_receipts.append(data)
        print(f"[FAKE RECEIPT] Order #{data.order_id} - Total: ${data.total}")
        return True

    def is_available(self) -> bool:
        return self._available

    def get_last_receipt(self) -> ReceiptData | None:
        return self._last_receipt

    def get_all_receipts(self) -> list[ReceiptData]:
        return list(self._printed_receipts)

    def clear(self) -> None:
        self._last_receipt = None
        self._printed_receipts.clear()

    def set_available(self, available: bool) -> None:
        self._available = available


class FakeKitchenPrinter(KitchenPrinter):
    """In-memory kitchen printer for development."""

    def __init__(self):
        self._last_ticket: KitchenTicketData | None = None
        self._printed_tickets: list[KitchenTicketData] = []
        self._available = True

    def print_ticket(self, data: KitchenTicketData) -> bool:
        self._last_ticket = data
        self._printed_tickets.append(data)
        print(f"[FAKE KITCHEN] Order #{data.order_id} ({data.order_type}) - {len(data.items)} items")
        return True

    def is_available(self) -> bool:
        return self._available

    def get_last_ticket(self) -> KitchenTicketData | None:
        return self._last_ticket

    def get_all_tickets(self) -> list[KitchenTicketData]:
        return list(self._printed_tickets)

    def clear(self) -> None:
        self._last_ticket = None
        self._printed_tickets.clear()

    def set_available(self, available: bool) -> None:
        self._available = available


class FakeCashDrawer(CashDrawer):
    """In-memory cash drawer for development."""

    def __init__(self):
        self._open_count = 0
        self._last_opened: float | None = None
        self._available = True

    def open(self) -> bool:
        self._open_count += 1
        self._last_opened = time.time()
        print(f"[FAKE DRAWER] Drawer opened (count: {self._open_count})")
        return True

    def is_available(self) -> bool:
        return self._available

    def get_open_count(self) -> int:
        return self._open_count

    def get_last_opened(self) -> float | None:
        return self._last_opened

    def set_available(self, available: bool) -> None:
        self._available = available


class FakeBarcodeScanner(BarcodeScanner):
    """Simulated barcode scanner for development."""

    def __init__(self):
        self._callback: Callable[[str], None] | None = None
        self._scanning = False
        self._available = True

    def start_scanning(self, callback: Callable[[str], None]) -> bool:
        self._callback = callback
        self._scanning = True
        return True

    def stop_scanning(self) -> None:
        self._callback = None
        self._scanning = False

    def is_available(self) -> bool:
        return self._available

    def simulate_scan(self, code: str) -> None:
        """Simulate a barcode scan for testing."""
        if self._callback and self._scanning:
            self._callback(code)

    def set_available(self, available: bool) -> None:
        self._available = available


class FakePaymentTerminal(PaymentTerminal):
    """Simulated payment terminal for development (always approves)."""

    def __init__(self):
        self._available = True
        self._last_transaction_id = None

    def charge(self, amount: Decimal, callback: Callable[[bool, str], None]) -> bool:
        # Simulate network delay
        def delayed_response():
            time.sleep(0.5)
            txn_id = f"TXN_{int(time.time() * 1000)}"
            self._last_transaction_id = txn_id
            callback(True, txn_id)

        threading.Thread(target=delayed_response, daemon=True).start()
        return True

    def refund(self, transaction_id: str, amount: Decimal, callback: Callable[[bool, str], None]) -> bool:
        def delayed_response():
            time.sleep(0.5)
            callback(True, f"REFUND_{transaction_id}")

        threading.Thread(target=delayed_response, daemon=True).start()
        return True

    def is_available(self) -> bool:
        return self._available

    def set_available(self, available: bool) -> None:
        self._available = available


# Global instances for easy access in development
fake_receipt_printer = FakeReceiptPrinter()
fake_kitchen_printer = FakeKitchenPrinter()
fake_cash_drawer = FakeCashDrawer()
fake_barcode_scanner = FakeBarcodeScanner()
fake_payment_terminal = FakePaymentTerminal()
