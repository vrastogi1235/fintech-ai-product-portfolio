"""Extra ways a customer might ask each knowledge-base question.

Written in general wording, without looking at the dev or held-out sets for phrasing.
"""
ALT_QUESTIONS = {
    "refund_timeline": ["When will the refunded money arrive", "How many days for a refund to show on my statement"],
    "refund_request": ["I want to send an item back and get my money", "What is the process to ask for a refund"],
    "payment_failed": ["My payment was unsuccessful", "The transaction was rejected, what are the usual causes"],
    "retry_payment": ["Should I attempt the payment again", "Is it fine to pay a second time after an error"],
    "update_card": ["Change the card used for my payments", "Where do I enter a new card number"],
    "fees": ["Will I be charged to use Paylet", "What do customers pay in fees"],
    "payout_schedule": ["How often does a merchant receive settlements", "What days are payouts made"],
    "payout_delayed": ["My merchant payout has not arrived", "Money from my sales is taking too long"],
    "change_email": ["Update the email address on my account", "I need a different email for my profile"],
    "reset_password": ["I cannot sign in because I lost my password", "How do I set a new password"],
    "receipts": ["Where can I download my payment receipt", "I need a copy of my purchase receipt"],
    "currencies": ["Can I pay in rupees dollars or euros", "Which money currencies work"],
    "upi_pending": ["My UPI transaction is stuck as pending", "Should I pay again while UPI shows pending"],
    "card_hold": ["There is a temporary hold on my card", "Money is blocked on my card but not charged"],
    "close_account": ["Please remove my Paylet profile for good", "How do I shut down my Paylet profile"],
    "support_hours": ["What time does customer support work", "On which days can I reach support"],
    "payment_methods": ["What can I use to pay", "Do you take cards or UPI"],
    "invoices": ["I need an invoice for what I paid", "How do I get a bill for my order"],
}
