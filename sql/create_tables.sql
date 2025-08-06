-- Удаляем таблицу, если она уже существует (для тестов)
DROP TABLE IF EXISTS sales;

-- Создаём таблицу sales
CREATE TABLE sales (
    id SERIAL PRIMARY KEY,
    doc_id VARCHAR(50) NOT NULL,
    shop_num INT NOT NULL,
    cash_num INT NOT NULL,
    item VARCHAR(255) NOT NULL,
    category VARCHAR(100) NOT NULL,
    amount INT NOT NULL CHECK (amount >= 1),
    price DECIMAL(10, 2) NOT NULL CHECK (price >= 0),
    discount DECIMAL(10, 2) NOT NULL DEFAULT 0 CHECK (discount >= 0),
    sale_date DATE NOT NULL,
    load_date TIMESTAMP DEFAULT NOW(),
    
    -- Ограничиваем дубли: один и тот же товар в одном чеке на одной кассе
    -- (но допускаем одинаковые товары в одном чеке — например, 2 бутылки)
    -- Уникальность будет по комбинации, если нужно строгое ограничение
    -- В данном случае: разрешаем дубли, но добавим индекс для поиска
    CONSTRAINT chk_price_non_negative CHECK (price >= 0),
    CONSTRAINT chk_discount_non_negative CHECK (discount >= 0)
);


CREATE INDEX idx_sales_sale_date ON sales (sale_date);
CREATE INDEX idx_sales_shop_cash ON sales (shop_num, cash_num);
CREATE INDEX idx_sales_doc_id ON sales (doc_id);
CREATE INDEX idx_sales_category ON sales (category);
CREATE INDEX idx_sales_date_shop ON sales (sale_date, shop_num);

COMMENT ON TABLE sales IS 'Таблица продаж, загруженных из кассовых выгрузок';

