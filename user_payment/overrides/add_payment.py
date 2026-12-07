import frappe
from frappe import _


def add_row_payment(doc, method):
    default_cash_account = frappe.get_value("Company", doc.company, "default_cash_account")
    doc.set("payments", [])

    if not doc.is_cash:
        doc.cash_account = default_cash_account
        return

    if not doc.get("cash_mode_of_payment"):
        frappe.throw(_("Mode of Payment is required for cash invoices"))

    account = frappe.db.get_value(
        "Mode of Payment Account",
        {"parent": doc.cash_mode_of_payment, "company": doc.company},
        "default_account",
    ) or default_cash_account

    if not account:
        frappe.throw(_("Please set an account for Mode of Payment {0} or a Default Cash Account for company {1}").format(doc.cash_mode_of_payment, doc.company))

    doc.cash_account = account
    doc.append("payments", {
        "mode_of_payment": doc.cash_mode_of_payment,
        "account": account,
        "amount": doc.rounded_total or doc.grand_total,
    })
