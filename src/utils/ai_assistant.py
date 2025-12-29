import google.generativeai as genai
import os

class AIAssistant:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("API key for Google Generative AI is not set in environment variables.")
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel("gemini-flash-latest")

    def analize_failure(self, scenario_name, error_message, screenshot_path):
        try:
            sample_file = genai.upload_file(path=screenshot_path, display_name="failure_screenshots")
            prompt = (
                f"Role: Lead SDET. Task: Root cause analysis of UI test failure.\n"
                f"Context: Scenario '{scenario_name}' failed. Error: {error_message}\n"
                f"Visual Evidence: See attached screenshot.\n\n"
                f"Constraint: Respond ONLY with these 3 lines (no intro/fluff):\n"
                f"► CAUSE: <Analyze visual state vs error. Mention specific elements/text seen>\n"
                f"► TYPE: <App Bug | Script Issue | Infrastructure/Timeout>\n"
                f"► FIX: <Technical solution (e.g., 'Update CSS selector', 'Increase wait', 'Check backend')>"
            )
            response = self.model.generate_content([prompt, sample_file])
            return response.text
        except Exception as e:
            return f"An error occurred while analyzing the failure: {str(e)}"