from django.forms.renderers import TemplatesSetting


class LibraryFormRenderer(TemplatesSetting):
    field_template_name = "components/field.html"


class BootstrapFormMixin:
    """Give every widget Bootstrap's control class and mark invalid fields."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            widget = field.widget
            input_type = getattr(widget, "input_type", None)
            base = {"checkbox": "form-check-input", "select": "form-select"}.get(input_type, "form-control")
            widget.attrs["class"] = f"{widget.attrs.get('class', '')} {base}".strip()

    def full_clean(self):
        super().full_clean()
        for name in self.errors:
            if name in self.fields:
                widget = self.fields[name].widget
                widget.attrs["class"] = f"{widget.attrs['class']} is-invalid"
