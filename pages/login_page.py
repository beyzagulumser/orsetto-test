# pages/login_page.py

class LoginLocators:
    # Daha spesifik ve tekil adresler kullanalım
    ACCEPT_BUTTON = "button:has-text('Accept')"
    EMAIL_INPUT = "input[type='email']"  # Sayfadaki e-posta kutusunun tipi genellikle budur
    PASSWORD_INPUT = "input[type='password']"
    SIGNIN_BUTTON = "button[type='submit']" # Genelde Sign In butonu 'submit' tipindedir
    ERROR_MESSAGE = ".alert-danger" # Hata mesajının kırmızı kutusu

class LoginPage:
    """Sadece  (actions) class"""
    def __init__(self, page):
        self.page = page
        # Locator sınıfına referans veriyoruz
        self.locators = LoginLocators

    def login_aksiyonu(self, email, sifre):
        # 1. Elemanın sayfada belirmesini bekle
        self.page.wait_for_selector(self.locators.EMAIL_INPUT)
        
        # 2. Önce kutucuğa tıkla (Senin tahmin ettiğin gibi odaklanmayı sağlar)
        self.page.locator(self.locators.EMAIL_INPUT).click()
        self.page.locator(self.locators.EMAIL_INPUT).fill(email)
        

        self.page.locator(self.locators.PASSWORD_INPUT).click()
        self.page.locator(self.locators.PASSWORD_INPUT).fill(sifre)
        
        
        self.page.locator(self.locators.SIGNIN_BUTTON).click()
    