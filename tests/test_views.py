"""Hazır ilk adım: S1'in yalnızca sayfa başlığı beklentisi.

S1'in diğer kontrollerini ve sonraki senaryoların testlerini siz ekleyiniz.
"""


def test_s1_page_heading(client):
    response = client.get("/")

    assert response.status_code == 200
    assert "Öğrenci Sorgulama" in response.content.decode("utf-8")

def test_s1_has_search_form(client):
    html = client.get("/").content.decode("utf-8")
    assert "<form" in html
    assert 'method="get"' in html.lower()


def test_s1_has_student_no_input(client):
	html = client.get("/").content.decode("utf-8")
	assert 'id="student-no"' in html
	assert 'name="student_no"' in html
	assert 'type="text"' in html
	assert "required" not in html
   
 
def test_s1_has_search_button(client):
	html = client.get("/").content.decode("utf-8")
	assert 'id="search-button"' in html 
  

def test_s1_shows_prompt_message(client):
	html = client.get("/").content.decode("utf-8")
	assert 'id="search-message"' in html 
	assert "Öğrenci numarası giriniz." in html
 

def test_s1_has_no_result_card(client):  
	html = client.get("/").content.decode("utf-8")
	assert 'id="student-result"' not in html	

def test_s2_search_shows_ada_deniz(client):
	response = client.get("/", {"student_no": "20260001"})
	html = response.content.decode("utf-8")

	assert response.status_code == 200
	assert "Öğrenci bulundu." in html
	assert 'id="student-result"' in html
	assert 'id="result-student-no"' in html
	assert 'id="result-full-name"' in html
	assert "Ada Deniz" in html
	assert "20260001" in html



def test_s3_search_shows_ege_kaya(client):
	response = client.get("/", {"student_no": "20260002"})
	html = response.content.decode("utf-8")

	assert response.status_code == 200
	assert '<span id="result-student-no">20260002</span>' in html
	assert '<span id="result-full-name">Ege Kaya</span>' in html
	assert "Ada Deniz" not in html



def test_s4_unknown_student_shows_not_found_message(client):
    response = client.get("/", {"student_no": "99999999"})
    html = response.content.decode("utf-8")

    assert response.status_code == 200
    assert "Öğrenci bulunamadı." in html
    assert 'id="student-result"' not in html


def test_s6_empty_search_shows_prompt_message(client):
    response = client.get("/", {"student_no": ""})
    html = response.content.decode("utf-8")

    assert response.status_code == 200
    assert "Öğrenci numarası giriniz." in html
    assert 'id="student-result"' not in html
