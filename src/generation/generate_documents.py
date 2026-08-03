import os
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq


load_dotenv()


client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


BASE_DIR = Path("data/knowledge_base")


def load_prompt():

    with open(
        "src/generation/prompts/operational_manual.md",
        "r",
        encoding="utf-8"
    ) as f:
        return f.read()


def generate_document(topic):

    prompt = load_prompt()

    prompt = prompt.replace(
        "{{topic}}",
        topic
    )

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.3
    )

    return response.choices[0].message.content



def save_document(
        folder,
        filename,
        content
):

    path = BASE_DIR / folder

    path.mkdir(
        parents=True,
        exist_ok=True
    )

    file = path / filename

    file.write_text(
        content,
        encoding="utf-8"
    )

    print(
        f"Saved {file}"
    )


if __name__ == "__main__":

    documents = [

        {
            "topic": "Wallet Account Creation Process",
            "folder": "02_wallet_operations",
            "filename": "wallet_creation.md"
        },

        {
            "topic": "Wallet Account Activation Process",
            "folder": "02_wallet_operations",
            "filename": "wallet_activation.md"
        },

        {
            "topic": "Wallet Suspension and Reactivation Process",
            "folder": "02_wallet_operations",
            "filename": "wallet_suspension.md"
        },

        {
            "topic": "Peer to Peer Money Transfer Process",
            "folder": "03_transaction_lifecycle",
            "filename": "p2p_transfer_process.md"
        },

        {
            "topic": "Transaction Failed Handling Process",
            "folder": "03_transaction_lifecycle",
            "filename": "transaction_failed.md"
        },

        {
            "topic": "Transaction Pending Resolution Process",
            "folder": "03_transaction_lifecycle",
            "filename": "transaction_pending.md"
        },

        {
            "topic": "Transaction Reversal Process",
            "folder": "03_transaction_lifecycle",
            "filename": "transaction_reversal.md"
        },

        {
            "topic": "Customer Account Verification Process",
            "folder": "06_kyc_aml",
            "filename": "kyc_verification.md"
        },

        {
            "topic": "Anti Money Laundering Transaction Monitoring",
            "folder": "06_kyc_aml",
            "filename": "aml_monitoring.md"
        },

        {
            "topic": "Fraud Detection and Prevention Process",
            "folder": "05_fraud_detection",
            "filename": "fraud_detection.md"
        },

        {
            "topic": "Payment Integration Management Process",
            "folder": "07_payment_integrations",
            "filename": "payment_integration.md"
        },

        {
            "topic": "Customer Support Ticket Resolution Process",
            "folder": "04_customer_support",
            "filename": "customer_support_process.md"
        },

        {
            "topic": "Payment Error Code Management",
            "folder": "08_error_codes",
            "filename": "payment_error_codes.md"
        },

        {
            "topic": "Operational Incident Management Process",
            "folder": "09_operational_procedures",
            "filename": "incident_management.md"
        },

        {
            "topic": "Digital Payment Frequently Asked Questions",
            "folder": "10_faq",
            "filename": "payment_faq.md"
        }
    ]


    for doc in documents:

        print(f"Generating {doc['topic']}")

        content = generate_document(
            doc["topic"]
        )

        save_document(
            doc["folder"],
            doc["filename"],
            content
        )