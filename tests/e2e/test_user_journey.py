import pytest
from playwright.sync_api import Page, expect

@pytest.fixture(scope="module")
def api_server():
    # In a real scenario, we'd start the Uvicorn server in a subprocess here
    # For now, we assume the user/CI starts it, or we rely on 'uvicorn-server' fixtures
    # But to keep it simple and reliable for this quick iteration:
    # We will assume server is NOT running and launch it? 
    # Or better: Just assert the server is reachable.
    pass

def test_homepage_loads(page: Page):
    try:
        page.goto("http://127.0.0.1:8000")
    except:
        pytest.skip("Server not running at 127.0.0.1:8000")

    expect(page).to_have_title("Multimodal Orchestrator")

def test_text_ingestion_flow(page: Page):
    page.goto("http://127.0.0.1:8000")
    try:
        page.wait_for_load_state("networkidle", timeout=3000)
    except:
        pass # Continue even if timeout
    
    # Debug: log console
    page.on("console", lambda msg: print(f"BROWSER LOG: {msg.text}"))

    # Type text
    page.fill("#textContent", "Automated Playwright Test Content")
    
    # Click Ingest
    page.click("text=Ingest Text")
    
    # Check for success message
    try:
        expect(page.locator("text=Text ingested successfully")).to_be_visible()
    except AssertionError:
        # Dump current chat content
        print("\n[DEBUG] Chat Content:")
        print(page.locator("#chatWindow").inner_text())
        raise

def test_query_flow(page: Page):
    page.goto("http://127.0.0.1:8000")
        
    page.fill("#queryInput", "What is the status?")
    page.click("text=Send")
    
    expect(page.locator(".message.user")).to_contain_text("What is the status?")
    expect(page.locator(".message.agent")).to_be_visible(timeout=10000)
