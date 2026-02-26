from django import template

register = template.Library()

@register.filter
def fighter_record(fighter):
    return fighter.record
