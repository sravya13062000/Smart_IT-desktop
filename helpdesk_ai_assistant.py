import json
# D1 - JSON Processing
ticket_json = '''
{
    "employee_id": 101,
    "department": "HR",
    "question": "My laptop is connected to Wi-Fi but internet is not working"
}
'''
ticket = json.loads(ticket_json)
print("Employee ID:", ticket["employee_id"])
print("Department:", ticket["department"])
print("Question:", ticket["question"])
response = {
    "employee_id": ticket["employee_id"],
    "detected_category": "Network",
    "suggested_action": "Check Wi-Fi settings and restart network adapter."
}
print(json.dumps(response, indent=4))
faq = {

    "password reset":
    "Use the company password reset portal. Never share your password with anyone.",

    "wifi internet":
    "Check whether Wi-Fi is enabled, reconnect to the approved network, and restart the network adapter.",

    "software access":
    "Raise an access request through the approved company service desk and include the business reason.",

    "laptop overheating":
    "Save your work, close unnecessary applications, keep ventilation areas clear and contact IT support.",

    "locked account":
    "Use the approved account unlock process or contact the IT service desk."
}
question = input("Ask your IT question: ").lower()

found = False

for keyword, answer in faq.items():

    if keyword in question:

        print("\nApproved Guidance:")
        print(answer)

        found = True
        break

if not found:

    print(
        "I could not find a verified answer. "
        "Please contact the IT service desk."
    )
# ======================
# D3 - Rule Based Agent
# ======================

def classify_issue(question):

    question = question.lower()

    if "wifi" in question or "internet" in question:
        return "Network"

    elif "password" in question or "account" in question:
        return "Access"

    elif "laptop" in question:
        return "Hardware"

    elif "software" in question:
        return "Software"

    else:
        return "General"


def search_faq(question):

    question = question.lower()

    for keyword, answer in faq.items():

        if keyword in question:
            return answer

    return None


def helpdesk_agent(question):

    category = classify_issue(question)

    answer = search_faq(question)

    if answer:
        action = answer
    else:
        action = (
            "Please contact the IT service desk."
        )

    result = {
        "category": category,
        "action": action,
        "status": "Resolved"
    }

    return result


print("\n--- Rule Based Agent ---")

user_question = input(
    "Enter issue for agent: "
)

result = helpdesk_agent(
    user_question
)

print(
    json.dumps(
        result,
        indent=4
    )
)