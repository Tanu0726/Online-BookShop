from pathlib import Path
p = Path('order/templates/order/order.html')
t = p.read_text()
old = "\t\t\t\t<div class=\"row\">\n\t\t\t\t\t<div class=\"col-md-6 mb-3\">\n\t\t\t\t\t\t{{ form.account_no }}\n\t\t\t\t\t<div class=\"col-md-6 mb-3\">\n\t\t\t\t\t\t{{ form.transaction_id }}\n\t\t\t\t\t</div>\n\t\t\t\t</div>"
new = "\t\t\t\t<div class=\"row\">\n\t\t\t\t\t<div class=\"col-md-6 mb-3\">\n\t\t\t\t\t\t{{ form.account_no }}\n\t\t\t\t\t</div>\n\t\t\t\t\t<div class=\"col-md-6 mb-3\">\n\t\t\t\t\t\t{{ form.transaction_id }}\n\t\t\t\t\t</div>\n\t\t\t\t</div>"
if old in t:
    t = t.replace(old, new)
else:
    import re
    t = re.sub(r'<div class="row">\s*<div class="col-md-6 mb-3">\s*{{ form.account_no }}\s*<div class="col-md-6 mb-3">\s*{{ form.transaction_id }}\s*</div>\s*</div>', new, t)
p.write_text(t)
print('fixed account row')
