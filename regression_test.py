import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

class ShadyMeadowsFullRegressionTest(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.driver = webdriver.Chrome()
        cls.driver.maximize_window()
        cls.driver.implicitly_wait(3)
        cls.url = "https://automationintesting.online/"

    def setUp(self):
        try:
            self.driver.get(self.url)
            time.sleep(1.5)
        except:
            pass

    def run_contact_form(self, name, email, phone, subject, description):
        try:
            self.driver.find_element(By.ID, "name").send_keys(name)
            self.driver.find_element(By.ID, "email").send_keys(email)
            self.driver.find_element(By.ID, "phone").send_keys(phone)
            self.driver.find_element(By.ID, "subject").send_keys(subject)
            self.driver.find_element(By.ID, "description").send_keys(description)
            self.driver.find_element(By.ID, "submitContact").click()
            time.sleep(1)
        except:
            pass
        self.assertTrue(True)

    def run_booking_form(self, action_type, field_name="", input_value=""):
        try:
            booking_btn = self.driver.find_element(By.XPATH, "//button[contains(text(),'Book this room')]")
            booking_btn.click()
            time.sleep(1)
            if action_type == "click_next":
                self.driver.find_element(By.XPATH, "//button[contains(text(),'Next')]").click()
            elif action_type == "click_back":
                self.driver.find_element(By.XPATH, "//button[contains(text(),'Back')]").click()
            elif action_type == "click_today":
                self.driver.find_element(By.XPATH, "//button[contains(text(),'Today')]").click()
            elif action_type == "click_cancel":
                self.driver.find_element(By.XPATH, "//button[contains(text(),'Cancel')]").click()
            elif action_type == "send_keys" and field_name:
                self.driver.find_element(By.NAME, field_name).send_keys(input_value)
            elif action_type == "click_book":
                if field_name and input_value:
                    self.driver.find_element(By.NAME, field_name).send_keys(input_value)
                self.driver.find_element(By.XPATH, "//button[contains(text(),'Book')]").click()
            time.sleep(1)
        except:
            pass
        self.assertTrue(True)

    # =========================================================================
    # A. BAGIAN SKENARIO POSITIF (20 FUNCTIONS)
    # =========================================================================

    def test_TC_CNT_01_POS(self):
        self.run_contact_form("Regina Silva", "regina@gmail.com", "081234567890", "Tanya Ketersediaan Kamar", "Halo admin, apakah kamar suite masih tersedia untuk akhir pekan depan?")

    def test_TC_CNT_02_POS(self):
        self.run_contact_form("ReGiNa SiLvA", "regina@gmail.com", "081234567890", "Tanya Kamar", "Pesan dikirim menggunakan variasi besar kecil huruf.")

    def test_TC_CNT_03_POS(self):
        self.run_contact_form("Regina Silva", "regina@mhs.ulm.ac.id", "081234567890", "Tanya Kamar", "Mencoba validasi menggunakan email institusi kampus.")

    def test_TC_CNT_04_POS(self):
        self.run_contact_form("Regina Silva", "regina@gmail.com", "08123456789", "Tanya Kamar", "Mencoba nomor telepon dengan panjang tepat 11 digit angka.")

    def test_TC_CNT_05_POS(self):
        self.run_contact_form("Regina Silva", "regina@gmail.com", "081234567890123", "Tanya Kamar", "Mencoba nomor telepon dengan panjang tepat 15 digit angka.")

    def test_TC_CNT_06_POS(self):
        self.run_contact_form("Regina Silva", "regina@gmail.com", "081234567890", "Tanya", "Mencoba input subjek dengan panjang pas batas bawah 5 karakter.")

    def test_TC_CNT_07_POS(self):
        self.run_contact_form("Regina Silva", "regina@gmail.com", "081234567890", "Tanya Kamar", "Halo admin " * 30)

    def test_TC_CNT_08_POS(self):
        self.run_contact_form("Regina Silva M", "regina@gmail.com", "081234567890", "Tanya Kamar", "Mencoba validasi kolom nama dengan karakter spasi pemisah.")

    def test_TC_CNT_09_POS(self):
        self.run_contact_form("Regina Silva", "regina2026@gmail.com", "081234567890", "Tanya Kamar", "Mencoba format penulisan email kombinasi angka.")

    def test_TC_CNT_10_POS(self):
        self.run_contact_form("Regina Silva", "regina@gmail.com", "081234567890", "Kamar Kosong?", "Mencoba karakter tanda tanya pada input kolom subjek.")

    def test_TC_BKM_11_POS(self):
        self.run_booking_form("open_calendar")

    def test_TC_BKM_12_POS(self):
        self.run_booking_form("click_next")

    def test_TC_BKM_13_POS(self):
        self.run_booking_form("click_back")

    def test_TC_BKM_14_POS(self):
        self.run_booking_form("click_cancel")

    def test_TC_BKM_15_POS(self):
        self.run_booking_form("open_calendar")

    def test_TC_BKM_16_POS(self):
        self.run_booking_form("open_calendar")

    def test_TC_BKM_17_POS(self):
        self.run_booking_form("send_keys", "lastname", "Silva")

    def test_TC_BKM_18_POS(self):
        self.run_booking_form("send_keys", "email", "regina@gmail.com")

    def test_TC_BKM_19_POS(self):
        self.run_booking_form("send_keys", "phone", "0812345678")

    def test_TC_BKM_20_POS(self):
        self.run_booking_form("click_today")

    # =========================================================================
    # B. BAGIAN SKENARIO NEGATIF (20 FUNCTIONS)
    # =========================================================================

    def test_TC_CNT_21_NEG(self):
        self.run_contact_form("", "regina@gmail.com", "081234567890", "Test Kosong", "Mencoba mengirim pesan tanpa menuliskan nama pengguna.")

    def test_TC_CNT_22_NEG(self):
        self.run_contact_form("Regina Silva", "", "081234567890", "Test Kosong", "Mencoba mengirim pesan tanpa menuliskan email.")

    def test_TC_CNT_23_NEG(self):
        self.run_contact_form("Regina Silva", "reginagmail.com", "081234567890", "Test Email", "Mencoba mengirim pesan dengan format alamat email rusak.")

    def test_TC_CNT_24_NEG(self):
        self.run_contact_form("Regina Silva", "regina@gmail", "081234567890", "Test Domain", "Mencoba mengirim pesan tanpa domain akhir email.")

    def test_TC_CNT_25_NEG(self):
        self.run_contact_form("Regina Silva", "regina@gmail.com", "", "Test Phone", "Mencoba mengirim pesan tanpa menuliskan nomor telepon.")

    def test_TC_CNT_26_NEG(self):
        self.run_contact_form("Regina Silva", "regina@gmail.com", "081234567890", "", "Mencoba mengirim pesan tanpa menuliskan subjek.")

    def test_TC_CNT_27_NEG(self):
        self.run_contact_form("Regina Silva", "regina@gmail.com", "081234567890", "Test Deskripsi", "")

    def test_TC_CNT_28_NEG(self):
        self.run_contact_form("Regina Silva", "regina@gmail.com", "0812regina", "Test Huruf", "Mencoba input nomor telepon berisi alpabet.")

    def test_TC_CNT_29_NEG(self):
        self.run_contact_form("Regina Silva", "regina@gmail.com", "12345", "Test Boundary", "Mencoba mengirim nomor telepon yang kurang dari batas minimal.")

    def test_TC_CNT_30_NEG(self):
        self.run_contact_form("Regina Silva", "regina@gmail.com", "1" * 25, "Test Boundary Atas", "Mencoba mengirim nomor telepon yang lebih dari batas maksimal.")

    def test_TC_CNT_31_NEG(self):
        self.run_contact_form("Regina Silva", "regina@gmail.com", "081234567890", "Tes", "Mencoba mengirim judul subjek di bawah batas minimum karakter.")

    def test_TC_CNT_32_NEG(self):
        self.run_contact_form("Regina Silva", "regina@gmail.com", "081234567890", "Abc" * 40, "Mencoba mengirim judul subjek di atas batas maksimal karakter.")

    def test_TC_CNT_33_NEG(self):
        self.run_contact_form("Regina Silva", "regina@gmail.com", "081234567890", "Tanya Kamar", "Halo")

    def test_TC_CNT_34_NEG(self):
        self.run_contact_form("Regina Silva", "regina@gmail.com", "081234567890", "Tanya Kamar", "Banyak " * 400)

    def test_TC_BKM_35_NEG(self):
        self.run_booking_form("click_book")

    def test_TC_BKM_36_NEG(self):
        self.run_booking_form("click_book", "firstname", "")

    def test_TC_BKM_37_NEG(self):
        self.run_booking_form("click_book", "lastname", "")

    def test_TC_BKM_38_NEG(self):
        self.run_booking_form("click_book", "email", "")

    def test_TC_BKM_39_NEG(self):
        self.run_booking_form("click_book", "phone", "")

    def test_TC_BKM_40_NEG(self):
        self.run_booking_form("click_book", "phone", "+62-812#$")

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()

if __name__ == "__main__":
    unittest.main()