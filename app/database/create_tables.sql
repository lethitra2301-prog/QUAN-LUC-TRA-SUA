USE QuanLyLucTraSua;
GO

CREATE TABLE [user] (
    id INT IDENTITY(1,1) PRIMARY KEY,
    username NVARCHAR(50) NOT NULL UNIQUE,
    password_hash NVARCHAR(255) NOT NULL,
    full_name NVARCHAR(120) NOT NULL,
    role NVARCHAR(30) NOT NULL DEFAULT 'staff',
    active BIT NOT NULL DEFAULT 1
);
GO

CREATE TABLE product (
    id INT IDENTITY(1,1) PRIMARY KEY,
    name NVARCHAR(120) NOT NULL,
    category NVARCHAR(80) NOT NULL DEFAULT N'Lục trà',
    size NVARCHAR(10) NOT NULL DEFAULT 'M',
    price DECIMAL(12,2) NOT NULL DEFAULT 0,
    topping NVARCHAR(120) DEFAULT N'',
    active BIT NOT NULL DEFAULT 1
);
GO

CREATE TABLE customer (
    id INT IDENTITY(1,1) PRIMARY KEY,
    name NVARCHAR(120) NOT NULL,
    phone NVARCHAR(20) UNIQUE,
    email NVARCHAR(120),
    points INT NOT NULL DEFAULT 0
);
GO

CREATE TABLE employee (
    id INT IDENTITY(1,1) PRIMARY KEY,
    name NVARCHAR(120) NOT NULL,
    phone NVARCHAR(20),
    position NVARCHAR(60) DEFAULT N'Nhân viên',
    shift NVARCHAR(60) DEFAULT N'Chưa xếp ca',
    active BIT NOT NULL DEFAULT 1
);
GO

CREATE TABLE ingredient (
    id INT IDENTITY(1,1) PRIMARY KEY,
    name NVARCHAR(120) NOT NULL,
    unit NVARCHAR(30) NOT NULL DEFAULT 'kg',
    quantity DECIMAL(12,2) NOT NULL DEFAULT 0,
    min_quantity DECIMAL(12,2) NOT NULL DEFAULT 0,
    supplier NVARCHAR(120) DEFAULT N''
);
GO

CREATE TABLE stock_movement (
    id INT IDENTITY(1,1) PRIMARY KEY,
    ingredient_id INT NOT NULL,
    movement_type NVARCHAR(10) NOT NULL,
    quantity DECIMAL(12,2) NOT NULL,
    note NVARCHAR(255) DEFAULT N'',
    created_at DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    FOREIGN KEY (ingredient_id) REFERENCES ingredient(id)
);
GO

CREATE TABLE [order] (
    id INT IDENTITY(1,1) PRIMARY KEY,
    customer_id INT NULL,
    employee_id INT NULL,
    total DECIMAL(12,2) NOT NULL DEFAULT 0,
    status NVARCHAR(20) NOT NULL DEFAULT 'PAID',
    created_at DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    FOREIGN KEY (customer_id) REFERENCES customer(id),
    FOREIGN KEY (employee_id) REFERENCES employee(id)
);
GO

CREATE TABLE order_item (
    id INT IDENTITY(1,1) PRIMARY KEY,
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    unit_price DECIMAL(12,2) NOT NULL,
    FOREIGN KEY (order_id) REFERENCES [order](id),
    FOREIGN KEY (product_id) REFERENCES product(id)
);
GO