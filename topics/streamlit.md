---
topic: Streamlit
logo: logos/streamlit.svg
links:
  - {title: "Streamlit documentation", url: "https://docs.streamlit.io/"}
---
Streamlit is an open-source Python framework, released under the Apache 2.0 license, for turning scripts into interactive web applications for data exploration, dashboards and machine learning demos. An app is a regular Python script that calls functions to render text, tables, charts and input widgets, with no HTML or JavaScript required. Snowflake acquired the company behind it in 2022, and apps can also run natively inside Snowflake, where data stays on the platform under its access controls.

Its execution model is the key concept: every user interaction reruns the script from top to bottom, which keeps code simple but makes state handling explicit. Session state stores values across reruns, while caching decorators avoid repeating expensive work such as loading data or models. In data work, Streamlit is common for internal tools, prototypes and analyst-facing front ends over a warehouse or an API. The trade-off is control: it excels at fast, data-centric interfaces, but complex multipage products with custom layouts or heavy concurrency usually fit a dedicated web stack better.
