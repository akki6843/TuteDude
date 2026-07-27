# Streamlit Assignment
 
Simple internal dashboard apps built with Streamlit, covering basic UI components, user inputs, calculations, and data display — no authentication, sessions, APIs, or databases used.

### NOTE : I use intellisense and for auto-complete which is a NON-AI setup (as per my knowledge) and use wisper-flow speech to text model for documentation, so that I do not have to type the documentation. These extensions save a lot of time and looks good. All the code written is purely from my own though and no cheating or funky business.
 
## Folder Structure
 
```
streamlit_assignment/
├── app_basic.py
├── app_discount.py
├── app_product_form.py
├── app_dashboard.py
└── README.md
```
 
## Requirements
 
- Python 3.8+
- Streamlit
Install dependencies:
```bash
pip install streamlit
```
 
## How to Run
 
Each task is a standalone app. Run any file individually from inside the `A8_StreamLit_app/` folder:
 
```bash
cd A8_StreamLit_app
streamlit run app_basic.py
```
 
Replace `app_basic.py` with the file name of whichever task you want to run.
 
---
 
## Task 1: Basic Streamlit App (`app_basic.py`)
 
A simple greeting app.
 
- Displays a title: "Welcome to Streamlit!"
- Takes the user's name via a text input box
- On clicking **"Greet Me"**, displays `Hello, <name>!`
**Components used:** `st.title()`, `st.text_input()`, `st.button()`, `st.write()`
 
---
 
## Task 2: Price Calculator (`app_discount.py`)
 
A discount calculator for product pricing.
 
- Takes the product price via number input
- Takes a discount percentage via a slider (0–50%)
- On clicking **"Calculate Final Price"**, computes and displays the discounted price
- Shows a Before | After comparison table  
**Example:**  
| Original Price | Discount | Final Price |  
|-----------------|----------|-------------|  
| 1000            | 10%      | 900         |  
 
**Components used:** `st.number_input()`, `st.slider()`, `st.button()`, `st.success()`, `st.table()`
 
---
 
## Task 3: Product Form (`app_product_form.py`)
 
A sidebar-based form for adding product details.
 
- Sidebar inputs: Product Name, Category (selectbox), Price
- On clicking **"Add Product"**, displays a success message and the entered product details in a clean format on the main page
**Components used:** `st.sidebar.text_input()`, `st.sidebar.selectbox()`, `st.sidebar.number_input()`, `st.sidebar.button()`, `st.success()`, `st.write()`
 
---
 
## Task 4: Mini Dashboard (`app_dashboard.py`)
 
A small sales dashboard.
 
- Title + description: "Simple Sales Dashboard"
- Selectbox to choose a month (January–April)
- Displays the selected month's sales figure using `st.metric()`
- Displays a bar chart of sales across all months, labeled by month name
**Components used:** `st.title()`, `st.write()`, `st.selectbox()`, `st.metric()`, `st.bar_chart()`
 
---
 
## Notes
 
- All apps are self-contained in single files, with no sessions, authentication, API calls, or database connections.
- Data used (product/sales info) is static and hardcoded within each script, as required by the assignment scope.
