from test_pass import validate_password
def test_val_pass():
    assert validate_password("Super_user_2026") is True

def test_val_toshort():
    assert validate_password("Super1") is False

def test_val_nodig():
    assert validate_password("SuperPuPeRMEGAuser") is False

def test_val_forbid():
    assert validate_password("Super_Admin_2026") is False