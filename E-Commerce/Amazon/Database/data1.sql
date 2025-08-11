CREATE DATABASE IF NOT EXISTS Amazon_Db;
USE Amazon_Db;


CREATE TABLE User (
    Id INT AUTO_INCREMENT PRIMARY KEY,
    Username VARCHAR(100),
    Email VARCHAR(100),
    Password VARCHAR(100),
    Role ENUM('User', 'Admin') DEFAULT 'User'
);
ALTER TABLE User
ADD CONSTRAINT unique_username UNIQUE (Username);

DELIMITER //
CREATE PROCEDURE RegisterUser(
    IN username VARCHAR(100),
    IN email VARCHAR(100),
    IN password VARCHAR(100),
    IN role VARCHAR(100)
)
BEGIN
    INSERT INTO User (Username, Email, Password, Role)
    VALUES (username, email, password, role);
END //
DELIMITER ;


DELIMITER //
CREATE PROCEDURE LoginUser(
    IN user_name VARCHAR(50),
    IN pass_word VARCHAR(100)
)
BEGIN
    SELECT Username, Role
    FROM User
    WHERE Username = user_name AND Password = pass_word;
END //
DELIMITER ;

select * from User;
show databases;

CREATE TABLE Product (
    ProductID INT AUTO_INCREMENT PRIMARY KEY,
    Name VARCHAR(100),
    Description TEXT,
    Price DECIMAL(10,2),
    Stock INT
);

select * from Product;


DELIMITER //
CREATE PROCEDURE view_products()
BEGIN
    SELECT * FROM Product;
END;
//
DELIMITER ;

-- Search product
DELIMITER //
CREATE PROCEDURE search_products(IN keyword VARCHAR(50))
BEGIN
    SELECT * FROM product
    WHERE 
        ProductID LIKE CONCAT('%', keyword, '%')
        OR Name LIKE CONCAT('%', keyword, '%')
        OR Description  LIKE CONCAT('%', keyword, '%')
        OR Price LIKE CONCAT('%', keyword, '%')
        OR Stock LIKE CONCAT('%', keyword, '%');
END;
//
DELIMITER ;

-- add product 
DELIMITER //
CREATE PROCEDURE add_product(
    IN pname VARCHAR(100),
    IN pdesc TEXT,
    IN pprice DECIMAL(10,2),
    IN pstock INT
)
BEGIN
    INSERT INTO Product (Name, Description, Price, Stock)
    VALUES (pname, pdesc, pprice, pstock);
END;
//
DELIMITER ;

DELIMITER //
CREATE PROCEDURE delete_product(IN pid INT)
BEGIN
    DELETE FROM Product WHERE ProductID = pid;
END;
//
DELIMITER ;

DELIMITER //
CREATE PROCEDURE get_product_by_id(IN pid INT)
BEGIN
    SELECT * FROM Product WHERE ProductID = pid;
END //
DELIMITER ;

drop procedure get_product_by_id;


CREATE TABLE Orders (
    OrderID INT AUTO_INCREMENT PRIMARY KEY,
    ProductID INT,
    Quantity INT,
    Username VARCHAR(100),
    PaymentMethod VARCHAR(50),
    Address TEXT,
    OrderDate DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (ProductID) REFERENCES Product(ProductID),
    FOREIGN KEY (Username) REFERENCES User(Username)
);
select * from Orders;
DELIMITER //
CREATE PROCEDURE insert_order(
    IN prod_id INT,
    IN qty INT,
    IN uname VARCHAR(100),
    IN pay_method VARCHAR(50),
    IN addr TEXT
)
BEGIN
    INSERT INTO Orders(ProductID, Quantity, Username, PaymentMethod, Address)
    VALUES (prod_id, qty, uname, pay_method, addr);
END //
DELIMITER ;



DELIMITER //
CREATE PROCEDURE update_stock(
    IN prod_id INT,
    IN qty INT
)
BEGIN
    UPDATE Product
    SET Stock = Stock - qty
    WHERE ProductID = prod_id AND Stock >= qty;
END //
DELIMITER ;


DELIMITER //

CREATE PROCEDURE view_orders_by_user(IN uname VARCHAR(100))
BEGIN
    SELECT 
        o.OrderID,
        o.ProductID,
        p.Name,
        o.Quantity,
        o.PaymentMethod,
        o.Address,
        o.OrderDate
    FROM Orders o
    JOIN Product p ON o.ProductID = p.ProductID
    WHERE o.Username = uname
    ORDER BY o.OrderDate DESC;
END //

DELIMITER ;



