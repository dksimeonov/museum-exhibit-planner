from django import template

register = template.Library()


@register.filter
def short_text(value, max_length=80):
    if not value:
        return ""
    value = str(value)

    if len(value) <= max_length:
        return value

    return value[:max_length - 3].rstrip() + "..."
