# GenAI Task 8 - Streamlit Applications

## Contents

This assignment contains four independent Streamlit apps in
`streamlit_assignment`:

- `app_basic.py` collects a name and displays a greeting when the button is
  clicked.
- `app_dashboard.py` displays sample monthly sales, a selected-month metric,
  and a bar chart.
- `app_discount.py` accepts a product price and discount percentage, then
  displays the final price and before/after table.
- `app_product_form.py` collects product details in the sidebar and displays
  them after submission.

## How to run

From the project root, run one app at a time. For example:

```bash
python -m streamlit run .\GenAI-Task8-KrishnansuMohapatra\streamlit_assignment\app_basic.py
```

Replace `app_basic.py` with `app_dashboard.py`, `app_discount.py`, or
`app_product_form.py` to run another app. Streamlit prints a local URL for
opening the app in a browser.

## How to interpret it

Each file is a separate interactive example. Use its controls in the browser
to provide inputs and observe how Streamlit reruns the script and updates the
display.
