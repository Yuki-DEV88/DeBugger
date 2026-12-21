import ast
import json
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel

load_dotenv()

class BugReport(BaseModel):
    has_bugs: bool
    severity: str
    explanation: str
    fixed_code: str

def analyze_code(code_snippet: str) -> dict:
    try:
        ast.parse(code_snippet)
        syntax_note = "No syntax errors detected."
    except SyntaxError as e:
        syntax_note = f"Syntax error detected: {e.lineno}: {e.msg}"

    client = genai.Client()
    
    response = client.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents = (
            "You are a strict Python code reviewer. Check for syntax errors, runtime errors, "
            "and likely logical mistakes (such as meaningless string comparisons like 'name > \"Yuki\"' "
            "when '==' was likely intended, unreachable branches, or unused variables).\n"
            f"Local syntax check result: {syntax_note}\n"
            f"Code snippet:\n{code_snippet}"
        ),
        config = {"response_mime_type": "application/json", "response_schema": BugReport}
    )

    return json.loads(response.text)

if __name__ == "__main__":
        broken_code = "def greet(name)\n print(f'Hi ' + name)"
        print(analyze_code(broken_code))
