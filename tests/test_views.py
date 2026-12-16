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