from nightshift.masking import Masker


def test_masks_tokens_and_keeps_the_line():
    m = Masker()
    line = "token ghp_" + "a" * 30 + " and Bearer " + "x" * 24
    out = m.line(line)
    assert "[MASK:github_token]" in out and "[MASK:bearer]" in out
    assert out.startswith("token ")
    assert m.counts == {"github_token": 1, "bearer": 1}


def test_email_but_not_example_domains():
    m = Masker()
    assert m.line("write to jane.doe@company.eu") == "write to [MASK:email]"
    assert m.line("see admin@example.com") == "see admin@example.com"


def test_password_value_but_not_code_references():
    m = Masker()
    assert m.line("password = hunter22") == "password = [MASK:password]"
    assert m.line("password = process.env.DB_PASSWORD") == "password = process.env.DB_PASSWORD"
    assert m.line("password: string") == "password: string"


def test_iban_and_card_need_valid_checksums():
    m = Masker()
    assert "[MASK:iban]" in m.line("IBAN DE89 3704 0044 0532 0130 00")
    assert "[MASK:iban]" not in m.line("ref DE00 1234 5678 9012 3456 78")
    assert "[MASK:card_number]" in m.line("card 4111 1111 1111 1111")
    assert "[MASK:card_number]" not in m.line("card 4111 1111 1111 1112")


def test_private_key_block_and_forbidden_value():
    m = Masker(forbidden=["s3cr3t-value"])
    out = m.text("-----BEGIN PRIVATE KEY-----\nAAAA\nBBBB\n-----END PRIVATE KEY-----\nkey s3cr3t-value")
    assert "AAAA" not in out and "BBBB" not in out and "s3cr3t-value" not in out
    assert m.counts["forbidden_value"] == 1


def test_legal_text_is_left_alone():
    m = Masker()
    s = "Article 33(1): the controller shall notify within 72 hours, see Regulation (EU) 2016/679 and CELEX 32016R0679."
    assert m.line(s) == s
