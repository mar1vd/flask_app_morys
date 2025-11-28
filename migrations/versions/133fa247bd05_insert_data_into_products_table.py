"""Insert data into products table

Revision ID: 133fa247bd05
Revises: 1ee29664c97e
Create Date: 2025-11-28 15:09:23.315997

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '133fa247bd05'
down_revision = '1ee29664c97e'
branch_labels = None
depends_on = None


def upgrade():
    op.execute(
        sa.text("""
               INSERT INTO products (name, price, active, category_id)
               VALUES 
                   ('Monitor 27"', 450.00, 1, NULL),
                   ('Keyboard Mechanical', 120.00, 1, NULL),
                   ('Headphones Gaming', 90.00, 1, NULL);
           """)
    )


def downgrade():
    op.execute(
        sa.text("""
                DELETE FROM products 
                WHERE name IN ('Monitor 27"', 'Keyboard Mechanical', 'Headphones Gaming');
            """)
    )
