import requests
import json
import sys
from datetime import datetime

def generate_webhook(name, reg_no, email):
    """Send initial POST request to generate webhook"""
    url = "https://bfhldevapigw.healthrx.co.in/hiring/generateWebhook/PYTHON"
    
    payload = {
        "name": name,
        "regNo": reg_no,
        "email": email
    }
    
    headers = {
        "Content-Type": "application/json"
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()  # Raise exception for non-200 status codes
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error generating webhook: {e}")
        sys.exit(1)

def submit_solution(webhook_url, access_token, final_query):
    """Submit SQL solution to the webhook URL"""
    headers = {
        "Authorization": access_token,
        "Content-Type": "application/json"
    }
    
    payload = {
        "finalQuery": final_query
    }
    
    try:
        response = requests.post(webhook_url, json=payload, headers=headers)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error submitting solution: {e}")
        sys.exit(1)

def get_sql_solution():
    """
    Solution for the SQL problem:
    Find the highest salary that was credited to an employee, but only for transactions that were not made on the 1st day of any month.
    Along with the salary, you need to extract the employee data like name, age and department who received this salary.
    """
    return """
SELECT 
    p.AMOUNT AS SALARY,
    CONCAT(e.FIRST_NAME, ' ', e.LAST_NAME) AS NAME,
    TIMESTAMPDIFF(YEAR, e.DOB, CURRENT_DATE()) AS AGE,
    d.DEPARTMENT_NAME AS DEPARTMENT_NAME
FROM 
    PAYMENTS p
JOIN 
    EMPLOYEE e ON p.EMP_ID = e.EMP_ID
JOIN 
    DEPARTMENT d ON e.DEPARTMENT = d.DEPARTMENT_ID
WHERE 
    DAY(p.PAYMENT_TIME) != 1
ORDER BY 
    p.AMOUNT DESC
LIMIT 1;
"""

def main():
    name = "John Doe"  
    reg_no = "REG12347" 
    email = "john@example.com" 
    
    print(f"Generating webhook for {name} ({reg_no})...")
    
    #here i generated the webhook
    webhook_data = generate_webhook(name, reg_no, email)
    webhook_url = webhook_data.get("webhook")
    access_token = webhook_data.get("accessToken")
    
    print(f"Webhook URL: {webhook_url}")
    print(f"Access Token: {access_token}")
    
    
    final_query = get_sql_solution()
    
    print("\n SQL Solution:")
    print(final_query)
    
    print("\nSubmit solution")
    result = submit_solution(webhook_url, access_token, final_query.strip())
    
    print("\nSubmission Result:")
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()