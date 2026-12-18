"""Selenium yaşam döngüsü çatısı; henüz test metodu yoktur.

İlk tarayıcı testinizi bu sınıfa test_ ile başlayan bir metot olarak ekleyiniz.
Metot yalnızca self alır; pytest fixture parametresi eklemeyiniz.
Sunucuyu ayrı terminalde başlatınız. pytest sunucuyu kendiliğinden açmaz.
"""
import os
import unittest

import pytest
from selenium import webdriver
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


@pytest.mark.browser
class StudentSearchFunctionalTests(unittest.TestCase):
	def setUp(self):
		options = webdriver.ChromeOptions()
		if os.environ.get("HEADLESS", "1") == "1":
			options.add_argument("--headless=new")
		options.add_argument("--window-size=1280,900")
		options.add_argument("--disable-dev-shm-usage")
		if os.environ.get("CHROME_NO_SANDBOX") == "1":
			options.add_argument("--no-sandbox")
		if os.environ.get("CHROME_BINARY"):
			options.binary_location = os.environ["CHROME_BINARY"]
		service = (
			Service(executable_path=os.environ["CHROMEDRIVER"])
			if os.environ.get("CHROMEDRIVER")
			else Service()
		)
		self.browser = webdriver.Chrome(service=service, options=options)
		self.browser.set_page_load_timeout(10)
		self.wait = WebDriverWait(self.browser, 5)
		self.base_url = os.environ.get("BASE_URL", "http://127.0.0.1:8000")

	def tearDown(self):
		if hasattr(self, "browser"):
			self.browser.quit()

	def test_s1_initial_page(self):
		self.browser.get(self.base_url)

		heading = self.browser.find_element(By.TAG_NAME, "h1")
		self.assertIn("Öğrenci Sorgulama", heading.text)

		self.browser.find_element(By.ID, "student-no")
		self.browser.find_element(By.ID, "search-button")

		message = self.browser.find_element(By.ID, "search-message")
		self.assertEqual(message.text, "Öğrenci numarası giriniz.")

		self.assertEqual(self.browser.find_elements(By.ID, "student-result"), [])

	def test_s2_search_existing_student(self):
		self.browser.get(self.base_url)

		self.browser.find_element(By.ID, "student-no").send_keys("20260001")
		self.browser.find_element(By.ID, "search-button").click()

		self.wait.until(
			lambda browser: browser.find_elements(By.ID, "student-result")
		)

		self.assertEqual(
			self.browser.find_element(By.ID, "result-full-name").text,
			"Ada Deniz",
		)
		self.assertEqual(
			self.browser.find_element(By.ID, "result-student-no").text,
			"20260001",
		)
		self.assertEqual(
			self.browser.find_element(By.ID, "search-message").text,
			"Öğrenci bulundu.",
		)

	def test_s4_unknown_student(self):
		self.browser.get(self.base_url)

		self.browser.find_element(By.ID, "student-no").send_keys("99999999")
		self.browser.find_element(By.ID, "search-button").click()

		def message_is_not_found(browser):
			try:
				return (
					browser.find_element(By.ID, "search-message").text
					== "Öğrenci bulunamadı."
				)
			except StaleElementReferenceException:
				return False

		self.wait.until(message_is_not_found)

		self.assertEqual(
			self.browser.find_elements(By.ID, "student-result"),
			[],
		)

	def test_s7_consecutive_queries(self):
		self.browser.get(self.base_url)

		def search(student_no):
			box = self.browser.find_element(By.ID, "student-no")
			box.clear()
			box.send_keys(student_no)
			self.browser.find_element(By.ID, "search-button").click()

		def result_name():
			for _ in range(3):
				try:
					found = self.browser.find_elements(By.ID, "result-full-name")
					if not found:
						return None
					return found[0].text
				except StaleElementReferenceException:
					continue
			return None

		search("20260001")
		self.wait.until(lambda b: result_name() == "Ada Deniz")
		self.assertEqual(
			self.browser.find_element(By.ID, "result-student-no").text,
			"20260001",
		)

		search("20260002")
		self.wait.until(lambda b: result_name() == "Ege Kaya")
		self.assertEqual(
			self.browser.find_element(By.ID, "result-student-no").text,
			"20260002",
		)

		search("999999999")
		self.wait.until(lambda b: result_name() is None)
		self.assertEqual(
			self.browser.find_element(By.ID, "search-message").text,
			"Öğrenci bulunamadı.",
		)
		self.assertEqual(self.browser.find_elements(By.ID, "student-result"), [])