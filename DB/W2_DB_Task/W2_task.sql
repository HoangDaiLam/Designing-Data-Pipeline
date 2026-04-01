CREATE TABLE directors (
    director_id SERIAL PRIMARY KEY,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    birth_year INT
);

CREATE TABLE movies (
    movie_id SERIAL PRIMARY KEY,
    director_id INT REFERENCES directors(director_id),
    title VARCHAR(100),
    release_year INT,
    genre VARCHAR(50)
);

INSERT INTO directors (first_name, last_name, birth_year)
VALUES
('Christopher', 'Nolan', 1970),
('Quentin', 'Tarantino', 1963),
('Greta', 'Gerwig', 1983);

INSERT INTO movies (director_id, title, release_year, genre)
VALUES
(1, 'Inception', 2010, 'Sci-Fi'),
(1, 'Interstellar', 2014, 'Sci-Fi'),
(2, 'Pulp Fiction', 1994, 'Crime'),
(3, 'Lady Bird', 2017, 'Drama');

SELECT 
    directors.first_name,
    directors.last_name,
    movies.title,
    movies.release_year,
    movies.genre
FROM movies
JOIN directors
    ON movies.director_id = directors.director_id;
