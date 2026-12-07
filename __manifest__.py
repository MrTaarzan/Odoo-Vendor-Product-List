{
	'name': 'Vendor Product List',
	'version': '20.0.1.0.0',
	'depends': ['base','purchase'],
	'category': 'Purchase',
	'summary': 'Show Products according to the selected Vendor',
	'author': 'Taarzan',
	'license': 'LGPL-3',
	'installable': True,
	'sequence': 20,
	'description': 'Product list can be filtered by selected vendor using a checkbox',
	'data': [
		'security/ir.access.csv',
		'views/purchase_views.xml',
	]
}