# How to Deploy Your Streamlit App

This guide provides instructions for deploying a Streamlit application on two popular platforms: Replit and Streamlit Cloud.

---

## Option 1: Deploying on Replit

Replit is a flexible online IDE that can host web applications. It's a great choice for quick prototyping and sharing.

### Deployment Steps

1.  **Create a New Repl:**
    *   Log in to Replit.
    *   Create a new Repl and select the "Python" template.

2.  **Add Your Files:**
    *   **Option A (Manual Upload):** Upload your `app.py` and `requirements.txt` files directly into the Replit file explorer.
    *   **Option B (GitHub):** Connect your Replit account to GitHub and clone the repository containing your project.

3.  **Install Dependencies:**
    *   Open the **Shell** tab in the Replit console.
    *   Run the following command to install the necessary packages:
        ```bash
        pip install -r requirements.txt
        ```

4.  **Run the App:**
    *   In the same **Shell** tab, start the Streamlit app:
        ```bash
        streamlit run app.py
        ```

5.  **Set the Run Command:**
    *   A new web-view pane will open showing your app. To make Replit automatically run the app whenever you start the repl, click the ".replit" file in the file explorer.
    *   Change the `run` variable to the Streamlit command:
        ```toml
        run = "streamlit run app.py"
        ```

6.  **Access Your App:**
    *   Replit provides a public URL for your running application, which you can find at the top of the web-view pane. Share this URL with others.

---

## Option 2: Deploying on Streamlit Cloud

Streamlit Cloud is the official platform for deploying and sharing Streamlit apps, offering seamless integration with GitHub.

### Deployment Steps

1.  **Push to GitHub:**
    *   Ensure your project is a GitHub repository.
    *   The repository **must** contain your `app.py` script and the `requirements.txt` file in the root directory.
    *   Push your latest code to GitHub.

2.  **Connect to Streamlit Cloud:**
    *   Log in to your Streamlit Cloud account (you can sign in with GitHub).
    *   Click the "New app" button.

3.  **Configure and Deploy:**
    *   **Repository:** Select the GitHub repository you just pushed.
    *   **Branch:** Choose the branch where your code is located (e.g., `main`).
    *   **Main file path:** Ensure `app.py` is selected as the entry point.
    *   Click the "Deploy!" button.

4.  **Access Your App:**
    *   Streamlit Cloud will build the application and host it on a public URL (e.g., `your-app-name.streamlit.app`). The deployment progress will be shown in the logs.

---

### Quick Troubleshooting Tips

*   **ModuleNotFoundError:** This is the most common error. Double-check that your `requirements.txt` file is correctly named, located in the root directory, and lists all necessary packages (`streamlit`, `numpy`, `matplotlib`, `scikit-learn`).
*   **Replit App Not Starting:** Make sure the `run` command in your `.replit` file is set correctly and there are no typos.
*   **Streamlit Cloud Deployment Fails:** Check the deployment logs on Streamlit Cloud. The error messages are usually very descriptive and will point to issues in your code or `requirements.txt` file.
