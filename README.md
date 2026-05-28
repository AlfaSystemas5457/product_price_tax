# Precio con Impuestos en Inventario

Módulo para Odoo 19.0 que muestra el precio con impuestos incluidos en las vistas kanban y listado de productos del módulo de inventario.

## Funcionalidad

- Agrega el campo calculado `price_with_tax` a `product.template` y `product.product`.
- En la **vista kanban**: reemplaza el precio de venta por el precio con impuestos.
- En la **vista list**: agrega una columna "Precio con Impuestos" junto al precio original.
- Calcula el precio usando los impuestos de venta (`taxes_id`) configurados en el producto.
- Si el producto no tiene impuestos configurados, muestra el precio base.

## Dependencias

- `product`
- `account`
- `stock`

## Instalación

1. Copiar el módulo en `extra-addons/`.
2. Actualizar la lista de módulos desde Apps.
3. Instalar "Precio con Impuestos en Inventario".
