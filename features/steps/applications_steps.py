from behave import when, then

@when('Find Easy Apply')
def easy_apply_first(context):
    context.app.applications_page.select_easy_apply_job()

@when("Baseline check")
def baseline_check(context):
    assert context.app.applications_page.verify_baseline()

@when('Apply Job')
def apply_job(context):
    context.app.applications_page.easy_apply_job()

@when('Cover letter insert')
def cover_insert(context):
    context.app.applications_page.file_cover_letter()

@when('Submit')
def submit_button(context):
    context.app.applications_page.next_submit_button()

@then('Job Applied be displayed')
def job_applied_displayed(context):
    assert context.app.applications_page.job_applied_displayed(), \
        "Resume was not submitted"
