from behave import when, then

@when('The user searches for job "{title}" in "{location}"')
def user_searches(context, title, location):
    context.app.search_page.search(title, location)

@then('Search results should be displayed')
def search_results(context):
    context.app.search_page.search_displayed()