"""4.1.0 content rework: close answers, confusers, loose matching, rotating clues, why-lines,
scenario and order cards, Clinic/Gym practice, and the mastery-check gate ignoring special decks."""

START_ON = """([deck, name]) => { startRound(deck, false);
  const i = round.qs.findIndex(x => x.st.name === name), t = round.qs[0];
  round.qs[0] = round.qs[i]; round.qs[i] = t; round.i = 0; playPage(); }"""


def on(page, deck, name):
    page.evaluate(START_ON, [deck, name])


def typ(page, v):
    page.fill("#ans", v)
    page.click("#go")


def fb(page):
    return page.locator("#answerSlot .barfb").inner_text()


def test_part_of_the_name_gets_one_free_retry(page):
    on(page, "ch1-cav", "Cranial cavity")
    typ(page, "cranial")
    assert page.evaluate("round.tries") == 0 and "Which body cavity" in fb(page)
    typ(page, "cranial")                       # the free retry is used up
    assert page.evaluate("round.tries") == 1


def test_generic_close_answer(page):
    on(page, "ch3-tr", "Receptor-mediated endocytosis")
    typ(page, "receptor")
    assert page.evaluate("round.tries") == 0 and "part of the answer" in fb(page)


def test_new_decks_never_lock_the_gate(page):
    assert page.evaluate("gateDecks('ch1').includes('ch1-home')") is False
    assert page.evaluate("coreDecks('ch1').includes('ch1-home')") is True


def test_written_close_message(page):
    on(page, "ch7-skull", "Foramen magnum")
    typ(page, "foramen")
    assert "big one" in fb(page) and page.evaluate("round.tries") == 0


def test_confuser_message_on_a_wrong_try(page):
    on(page, "ch7-skull", "Foramen magnum")
    typ(page, "vertebral foramen")
    assert "skull base" in fb(page) and page.evaluate("round.tries") == 1


def test_another_cards_answer_says_what_it_is(page):
    on(page, "ch7-vert", "Vertebral foramen")
    typ(page, "spinous process")
    assert "That's the Spinous process" in fb(page)


def test_word_order_and_of_the_do_not_matter(page):
    on(page, "ch7-thor", "Body of the sternum")
    typ(page, "sternum body")
    assert page.evaluate("round.state") == "done" and page.locator(".fb.ok").count() == 1


def test_clue_rotates_and_why_line_shows(page):
    on(page, "ch7-vert", "Atlas")
    c1 = page.locator(".desc").inner_text()
    on(page, "ch7-vert", "Atlas")
    assert page.locator(".desc").inner_text() != c1
    typ(page, "c1")
    assert page.locator("#why").count() == 1


def test_scenario_card_two_tries(page):
    page.evaluate("startRound('ch7-app', true, 'mix')")
    wrong = page.evaluate("round.qs[0].choices.findIndex(c=>!c.right)")
    right = page.evaluate("round.qs[0].choices.findIndex(c=>c.right)")
    page.locator("[data-choice]").nth(wrong).click()
    assert page.evaluate("round.tries") == 1 and page.evaluate("round.state") == "ask"
    page.locator("[data-choice]").nth(right).click()
    assert page.evaluate("round.qs[0].res") == "second"


def test_order_card_in_typed_and_study_rounds(page):
    for start in ("startRound('ch7-ord')", "startMC('ch7-ord')"):
        page.evaluate(start)
        for s in page.evaluate("round.qs[0].st.order"):
            page.locator(f'[data-place="{s}"]').click()
        page.click("#ordcheck")
        assert page.locator(".fb.ok").count() == 1


def test_clinic_or_gym_only_is_practice(page):
    page.evaluate("startRound('ch7-app', true, 'gym')")
    assert page.evaluate("round.qs.every(q=>q.st.flavor==='gym')")
    page.evaluate("round.qs.forEach(q=>q.res='first'); round.credit=round.qs.length; round.first=round.qs.length; finish()")
    assert page.evaluate("DATA.best['ch7-app']") is None


def test_special_decks_do_not_gate_the_mastery_check(page):
    assert page.evaluate("coreDecks('ch7').length") == 4
    assert page.evaluate("unitDecks('ch7').length") == 6
    assert page.evaluate("checkUnlock('ch7').total") == 4
