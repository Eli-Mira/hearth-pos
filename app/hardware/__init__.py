"""Hardware abstraction package exports."""
from app.hardware.escpos import (
    EscposCashDrawer,
    EscposKitchenPrinter,
    EscposReceiptPrinter,
)
from app.hardware.fake import (
    FakeBarcodeScanner,
    FakeCashDrawer,
    FakeKitchenPrinter,
    FakePaymentTerminal,
    FakeReceiptPrinter,
    fake_barcode_scanner,
    fake_cash_drawer,
    fake_kitchen_printer,
    fake_payment_terminal,
    fake_receipt_printer,
)
from app.hardware.interfaces import (
    BarcodeScanner,
    CashDrawer,
    KitchenPrinter,
    KitchenTicketData,
    KitchenTicketItem,
    PaymentTerminal,
    ReceiptData,
    ReceiptItem,
    ReceiptPayment,
    ReceiptPrinter,
)

__all__ = [
    "ReceiptPrinter", "KitchenPrinter", "CashDrawer", "BarcodeScanner", "PaymentTerminal",
    "ReceiptData", "ReceiptItem", "ReceiptPayment",
    "KitchenTicketData", "KitchenTicketItem",
    "FakeReceiptPrinter", "FakeKitchenPrinter", "FakeCashDrawer",
    "FakeBarcodeScanner", "FakePaymentTerminal",
    "fake_receipt_printer", "fake_kitchen_printer", "fake_cash_drawer",
    "fake_barcode_scanner", "fake_payment_terminal",
    "EscposReceiptPrinter", "EscposKitchenPrinter", "EscposCashDrawer",
]
