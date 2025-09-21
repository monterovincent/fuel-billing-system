# Fuel Billing System (Python)

A Python program developed as part of SAIT Programming  course.  
This project simulates a fuel station billing system with features such as input validation, bulk discounts, GST calculation by province, and formatted invoice generation.  
It demonstrates fundamental programming concepts like variables, conditionals, constants, and input/output.

---

 Features
- Handles Gas and Oil purchases  
-  **Discounts:
  - Gas > 4000 litres → 10% discount  
  - Oil > 8 cases → 10% discount  
-GST by Province:
  - AB, BC, MB, NT, NU, QC, SK, YT → 5%  
  - ON → 13%  
  - All others → 15%  
-  Input validation for fuel type and quantity  
-  **Formatted invoice output with subtotal, GST, and total  

---

 Example Run
```
Enter G for Gas or O for Oil: g  
Enter quantity (litres for gas, cases for oil): 5000  
Enter province: AB  

------- Invoice ------
Fuel type: Gas
Quantity: 5000 litres
Subtotal: $4815.00
GST (5%): $240.75
Total bill: $5055.75
----------------------
```

---

 Project Structure
```
fuel-billing-system/

 fuel_billing_system.py      # Main Python program
 flowchart.pdf               # Flowchart showing logic
 test_output.txt             # Test run outputs (7 scenarios)
 Peer_Assessment_Review.docx # Peer review form (optional)
README.md                   # Project documentation
```

---

 Technologies
- Python 3  
- Flowchart design (draw.io)  
- GitHub for version control and portfolio presentation  

---

 Author
- Ebube Okutalukwe  
- Student, Software Development @ SAIT  
- [LinkedIn](https://www.linkedin.com/in/ebube-vincent/) | [GitHub](https://github.com/monterovincent)
