import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width':1080,'height':1350})
        await pg.goto('file:///home/claude/work/post.html')
        await pg.wait_for_timeout(500)
        await pg.screenshot(path='Beanze-PUBG-UC-post.png')
        await b.close()
asyncio.run(main())
