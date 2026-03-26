from app import message

def test_message():
	assert message() == "CI/CD Pipeline using Jenkins, Git, and Docker"
