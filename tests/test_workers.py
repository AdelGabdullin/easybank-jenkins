import allure

def test_worker_id_1(worker_id):
    allure.attach(
        worker_id,
        name="Worker ID",
        attachment_type=allure.attachment_type.TEXT
    )
    assert worker_id

def test_worker_id_2(worker_id):
    allure.attach(
        worker_id,
        name="Worker ID",
        attachment_type=allure.attachment_type.TEXT
    )
    assert worker_id

def test_worker_id_3(worker_id):
    allure.attach(
        worker_id,
        name="Worker ID",
        attachment_type=allure.attachment_type.TEXT
    )
    assert worker_id

def test_worker_id_4(worker_id):
    allure.attach(
        worker_id,
        name="Worker ID",
        attachment_type=allure.attachment_type.TEXT
    )
    assert worker_id