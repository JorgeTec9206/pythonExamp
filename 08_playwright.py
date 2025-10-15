from playwright.sync_api import sync_playwright

url = "https://kaanmkt.com"
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=2000)
    page = browser.new_page()
    page.goto(url)
    
    first_article_anchor = page.locator('article a').first
    print(first_article_anchor.text_content())
    first_article_anchor.click()

    page.wait_for_load_state()

    #first_image = page.locator('main img').first
    #image_src = first_image.get_attribute('src')
    #print(f"La imagen de primer curso es : {image_src}")

    curso_content_container = page.locator('text=Automatizacion')
    curso_content_sibiling = curso_content_container.locator('xpath=/div')

    browser.close()