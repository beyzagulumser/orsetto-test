from pages.login_page import LoginPage
from playwright.sync_api import expect
import json
import os

def test_invalid_login(page):
    # 1. JSON Verisini Oku
    # Dosya yolunu data/test_data.json olarak ayarlıyoruz
    current_dir = os.path.dirname(__file__)
    data_path = os.path.join(current_dir, '..', 'data', 'test_data.json')
    
    with open(data_path, 'r') as f:
        data = json.load(f)

    # 2. Sayfa Objelerini Başlat
    login = LoginPage(page)

    # 3. TC_001: Başarısız kullanıcı girişi testi
    page.goto(data["base_url"])

    # Eylemi gerçekleştir (Methodu çağır)
    login.login_aksiyonu(
        data["invalid_user"]["email"], 
        data["invalid_user"]["password"]
    )

    # 4. Doğrulama (Assertion)
    # Hata mesajının görünmesini bekliyoruz
    # locator(login.locators.ERROR_MESSAGE) senin LoginPage dosandaki locator'ı kullanır
    expect(page.locator(login.locators.ERROR_MESSAGE)).to_be_visible()
