from flask_wtf import FlaskForm
from flask_wtf.file import FileAllowed, FileRequired, FileSize
from wtforms import FileField, StringField, TextAreaField, SelectField
from wtforms.validators import DataRequired, Email, Length, Optional


class ContactForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(), Length(max=120)])
    email = StringField("Email", validators=[DataRequired(), Email(), Length(max=180)])
    phone = StringField("Phone", validators=[DataRequired(), Length(max=40)])
    service = SelectField("Service", choices=[
        ("", "Select a service"),
        ("web-development", "Web Application Development"),
        ("app-development", "App Development"),
        ("digital-marketing", "Digital Marketing"),
        ("data-analytics", "Data Analytics"),
        ("dba", "Database Administration"),
        ("ai-solutions", "AI Solutions"),
        ("it-solutions", "IT Solutions"),
    ], validators=[DataRequired()])
    message = TextAreaField("Message", validators=[DataRequired(), Length(min=10, max=3000)])


class QuoteForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(), Length(max=120)])
    phone = StringField("Phone", validators=[DataRequired(), Length(max=40)])
    email = StringField("Email", validators=[DataRequired(), Email(), Length(max=180)])
    service = SelectField("Service", choices=[
        ("web-development", "Web Application Development"),
        ("app-development", "App Development"),
        ("digital-marketing", "Digital Marketing"),
        ("data-analytics", "Data Analytics"),
        ("dba", "Database Administration"),
        ("ai-solutions", "AI Solutions"),
        ("it-solutions", "IT Solutions"),
    ], validators=[DataRequired()])
    project_type = SelectField("Project type", choices=[
        ("new-project", "New project"),
        ("modernization", "Modernization"),
        ("managed-support", "Managed support"),
        ("assessment", "Assessment"),
    ], validators=[DataRequired()])
    budget = SelectField("Budget range", choices=[
        ("not-sure", "Not sure yet"),
        ("under-25k", "Under [BUDGET_PLACEHOLDER]"),
        ("25k-50k", "[BUDGET_RANGE_PLACEHOLDER]"),
        ("50k-plus", "[BUDGET_RANGE_PLACEHOLDER]"),
    ], validators=[DataRequired()])
    timeline = SelectField("Timeline", choices=[
        ("1-3-months", "1–3 months"),
        ("3-6-months", "3–6 months"),
        ("6-plus-months", "6+ months"),
        ("flexible", "Flexible"),
    ], validators=[DataRequired()])
    description = TextAreaField("Project description", validators=[DataRequired(), Length(min=20, max=5000)])


class ApplicationForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(), Length(max=120)])
    email = StringField("Email", validators=[DataRequired(), Email(), Length(max=180)])
    phone = StringField("Phone", validators=[DataRequired(), Length(max=40)])
    experience = StringField("Experience", validators=[DataRequired(), Length(max=80)])
    note = TextAreaField("Cover note", validators=[Optional(), Length(max=3000)])
    resume = FileField(
        "Resume (PDF, DOC or DOCX)",
        validators=[
            FileRequired(),
            FileAllowed(["pdf", "doc", "docx"], "Resume must be PDF, DOC or DOCX."),
            FileSize(max_size=5 * 1024 * 1024),
        ],
    )
