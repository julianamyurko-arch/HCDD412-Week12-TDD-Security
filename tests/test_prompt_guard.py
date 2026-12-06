from tdd_lab.prompt_guard import build_prompt


def test_user_input_is_delimited():
    prompt = build_prompt("hello")

    assert "<user_input>" in prompt
    assert "</user_input>" in prompt