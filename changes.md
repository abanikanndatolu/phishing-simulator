Navigation: All st.switch_page() replaced with session state navigation (set_page/get_page).
Confirmation: All st.confirm() replaced with confirm_action() (checkbox).
Form Buttons: Only one submit button per form; "Add Another Target" handled outside form logic.
Email Validation: Added is_valid_email() using email_validator.
HTML Preview: Used st.components.v1.html() for landing page previews.
Unused Imports: Removed.
Division by Zero: All rates guarded.
DataFrame Access: Checked for .empty before .iloc[0].
General: Added comments and marked all major changes with # CHANGE:.

