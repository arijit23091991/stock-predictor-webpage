from main import templates
print('templates type:', type(templates))
print('templates directory:', getattr(templates, 'directory', None))
try:
    tpl = templates.get_template('index.html')
    print('loaded template:', tpl)
except Exception as e:
    import traceback
    traceback.print_exc()
