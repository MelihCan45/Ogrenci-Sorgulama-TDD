"""find_student için birim testlerini senaryo sırasıyla buraya yazınız.

İlgili senaryonun beklentisini testte kurduktan sonra student_search.py
dosyasındaki uygulamayı geliştiriniz. Bu dosyada henüz test yoktur.
"""
from student_data import STUDENTS
from student_search import find_student


def test_s2_find_student_returns_ada_deniz():
	result = find_student(STUDENTS, "20260001")

	assert result == {"student_no": "20260001", "full_name": "Ada Deniz"}
    

def test_s3_find_student_returns_ege_kaya():
	result = find_student(STUDENTS, "20260002")

	assert result == {"student_no": "20260002", "full_name": "Ege Kaya"}


def test_s4_unknown_student_returns_none():
    result = find_student(STUDENTS, "99999999")
    assert result is None


def test_s5_partial_student_number_returns_none():
    result = find_student(STUDENTS, "2026")
    assert result is None


def test_s6_empty_student_number_returns_none():
    result = find_student(STUDENTS, "")
    assert result is None

def test_s8_does_not_mutate_students_and_is_repeatable():
    original_snapshot = [dict(student) for student in STUDENTS]

    first_existing = find_student(STUDENTS, "20260001")
    second_existing = find_student(STUDENTS, "20260001")
    other_existing = find_student(STUDENTS, "20260002")
    missing_first = find_student(STUDENTS, "99999999")
    missing_second = find_student(STUDENTS, "99999999")
    partial = find_student(STUDENTS, "2026")
    empty = find_student(STUDENTS, "")

    assert STUDENTS == original_snapshot
    assert [s["student_no"] for s in STUDENTS] == [
        s["student_no"] for s in original_snapshot
    ]
    assert first_existing == {"student_no": "20260001", "full_name": "Ada Deniz"}
    assert first_existing == second_existing
    assert other_existing == {"student_no": "20260002", "full_name": "Ege Kaya"}
    assert missing_first is None
    assert missing_first is missing_second
    assert partial is None
    assert empty is None
def test_s9_trims_whitespace_around_student_number():
    result = find_student(STUDENTS, "  20260001  ")
    assert result == {"student_no": "20260001", "full_name": "Ada Deniz"}