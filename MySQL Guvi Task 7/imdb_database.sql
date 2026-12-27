CREATE DATABASE IF NOT EXISTS IMDB;
USE IMDB;

CREATE TABLE IF NOT EXISTS users (
    user_id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(80) NOT NULL UNIQUE,
    email VARCHAR(255) NOT NULL UNIQUE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS movies (
    movie_id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(200) NOT NULL,
    release_year SMALLINT UNSIGNED NOT NULL,
    runtime_minutes SMALLINT UNSIGNED,
    description VARCHAR(1000)
);

-- One movie can have several image or video records.
CREATE TABLE IF NOT EXISTS media (
    media_id INT PRIMARY KEY AUTO_INCREMENT,
    movie_id INT NOT NULL,
    media_type ENUM('Image', 'Video') NOT NULL,
    media_url VARCHAR(500) NOT NULL,
    caption VARCHAR(255),
    CONSTRAINT fk_media_movie
        FOREIGN KEY (movie_id) REFERENCES movies(movie_id)
        ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS genres (
    genre_id INT PRIMARY KEY AUTO_INCREMENT,
    genre_name VARCHAR(80) NOT NULL UNIQUE
);

-- This junction table supports many genres for each movie.
CREATE TABLE IF NOT EXISTS movie_genres (
    movie_id INT NOT NULL,
    genre_id INT NOT NULL,
    PRIMARY KEY (movie_id, genre_id),
    CONSTRAINT fk_movie_genres_movie
        FOREIGN KEY (movie_id) REFERENCES movies(movie_id)
        ON DELETE CASCADE,
    CONSTRAINT fk_movie_genres_genre
        FOREIGN KEY (genre_id) REFERENCES genres(genre_id)
        ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS reviews (
    review_id INT PRIMARY KEY AUTO_INCREMENT,
    movie_id INT NOT NULL,
    user_id INT NOT NULL,
    rating TINYINT UNSIGNED NOT NULL,
    review_text TEXT NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_review_rating CHECK (rating BETWEEN 1 AND 10),
    CONSTRAINT fk_reviews_movie
        FOREIGN KEY (movie_id) REFERENCES movies(movie_id)
        ON DELETE CASCADE,
    CONSTRAINT fk_reviews_user
        FOREIGN KEY (user_id) REFERENCES users(user_id)
        ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS artists (
    artist_id INT PRIMARY KEY AUTO_INCREMENT,
    full_name VARCHAR(150) NOT NULL,
    birth_year SMALLINT UNSIGNED
);

CREATE TABLE IF NOT EXISTS skills (
    skill_id INT PRIMARY KEY AUTO_INCREMENT,
    skill_name VARCHAR(80) NOT NULL UNIQUE
);

-- Artists and skills form a many-to-many relationship.
CREATE TABLE IF NOT EXISTS artist_skills (
    artist_id INT NOT NULL,
    skill_id INT NOT NULL,
    PRIMARY KEY (artist_id, skill_id),
    CONSTRAINT fk_artist_skills_artist
        FOREIGN KEY (artist_id) REFERENCES artists(artist_id)
        ON DELETE CASCADE,
    CONSTRAINT fk_artist_skills_skill
        FOREIGN KEY (skill_id) REFERENCES skills(skill_id)
        ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS film_roles (
    role_id INT PRIMARY KEY AUTO_INCREMENT,
    role_name VARCHAR(80) NOT NULL UNIQUE
);

-- The composite key allows an artist to have multiple roles in one movie.
CREATE TABLE IF NOT EXISTS movie_artist_roles (
    movie_id INT NOT NULL,
    artist_id INT NOT NULL,
    role_id INT NOT NULL,
    character_name VARCHAR(150),
    PRIMARY KEY (movie_id, artist_id, role_id),
    CONSTRAINT fk_movie_artist_roles_movie
        FOREIGN KEY (movie_id) REFERENCES movies(movie_id)
        ON DELETE CASCADE,
    CONSTRAINT fk_movie_artist_roles_artist
        FOREIGN KEY (artist_id) REFERENCES artists(artist_id)
        ON DELETE CASCADE,
    CONSTRAINT fk_movie_artist_roles_role
        FOREIGN KEY (role_id) REFERENCES film_roles(role_id)
        ON DELETE CASCADE
);

INSERT IGNORE INTO users (user_id, username, email) VALUES
    (1, 'asha_reviews', 'asha@example.com'),
    (2, 'ravi_movies', 'ravi@example.com'),
    (3, 'mina_cinema', 'mina@example.com');

INSERT IGNORE INTO movies (movie_id, title, release_year, runtime_minutes, description) VALUES
    (1, 'Inception', 2010, 148, 'A team enters dreams to complete a difficult mission.'),
    (2, 'Interstellar', 2014, 169, 'Explorers travel through space to find a future for humanity.'),
    (3, 'The Dark Knight', 2008, 152, 'Batman faces a criminal who challenges Gotham City.');

INSERT IGNORE INTO media (media_id, movie_id, media_type, media_url, caption) VALUES
    (1, 1, 'Image', 'https://example.com/inception-poster.jpg', 'Inception poster'),
    (2, 1, 'Video', 'https://example.com/inception-trailer.mp4', 'Inception trailer'),
    (3, 2, 'Image', 'https://example.com/interstellar-poster.jpg', 'Interstellar poster'),
    (4, 2, 'Video', 'https://example.com/interstellar-trailer.mp4', 'Interstellar trailer'),
    (5, 3, 'Image', 'https://example.com/dark-knight-poster.jpg', 'The Dark Knight poster');

INSERT IGNORE INTO genres (genre_id, genre_name) VALUES
    (1, 'Science Fiction'),
    (2, 'Thriller'),
    (3, 'Drama'),
    (4, 'Action');

INSERT IGNORE INTO movie_genres (movie_id, genre_id) VALUES
    (1, 1), (1, 2),
    (2, 1), (2, 3),
    (3, 2), (3, 4);

INSERT IGNORE INTO reviews (review_id, movie_id, user_id, rating, review_text) VALUES
    (1, 1, 1, 9, 'A clever story with memorable visuals.'),
    (2, 1, 2, 8, 'Enjoyable on a second viewing.'),
    (3, 2, 1, 9, 'A moving science-fiction adventure.'),
    (4, 3, 3, 10, 'A strong action film with excellent performances.');

INSERT IGNORE INTO artists (artist_id, full_name, birth_year) VALUES
    (1, 'Christopher Nolan', 1970),
    (2, 'Leonardo DiCaprio', 1974),
    (3, 'Hans Zimmer', 1957),
    (4, 'Anne Hathaway', 1982);

INSERT IGNORE INTO skills (skill_id, skill_name) VALUES
    (1, 'Directing'),
    (2, 'Acting'),
    (3, 'Writing'),
    (4, 'Composing'),
    (5, 'Producing');

INSERT IGNORE INTO artist_skills (artist_id, skill_id) VALUES
    (1, 1), (1, 3), (1, 5),
    (2, 2),
    (3, 4),
    (4, 2);

INSERT IGNORE INTO film_roles (role_id, role_name) VALUES
    (1, 'Director'),
    (2, 'Actor'),
    (3, 'Writer'),
    (4, 'Composer'),
    (5, 'Producer');

INSERT IGNORE INTO movie_artist_roles (movie_id, artist_id, role_id, character_name) VALUES
    (1, 1, 1, NULL),
    (1, 1, 3, NULL),
    (1, 2, 2, 'Dom Cobb'),
    (1, 3, 4, NULL),
    (2, 1, 1, NULL),
    (2, 3, 4, NULL),
    (2, 4, 2, 'Brand');

-- Example queries for the requested relationships.
SELECT m.title, me.media_type, me.media_url
FROM movies AS m
JOIN media AS me ON me.movie_id = m.movie_id
ORDER BY m.movie_id, me.media_id;

SELECT m.title, g.genre_name
FROM movies AS m
JOIN movie_genres AS mg ON mg.movie_id = m.movie_id
JOIN genres AS g ON g.genre_id = mg.genre_id
ORDER BY m.movie_id, g.genre_name;

SELECT m.title, u.username, r.rating, r.review_text
FROM reviews AS r
JOIN movies AS m ON m.movie_id = r.movie_id
JOIN users AS u ON u.user_id = r.user_id
ORDER BY m.movie_id, r.review_id;

SELECT a.full_name, s.skill_name
FROM artists AS a
JOIN artist_skills AS ars ON ars.artist_id = a.artist_id
JOIN skills AS s ON s.skill_id = ars.skill_id
ORDER BY a.artist_id, s.skill_name;

SELECT m.title, a.full_name, fr.role_name, mar.character_name
FROM movie_artist_roles AS mar
JOIN movies AS m ON m.movie_id = mar.movie_id
JOIN artists AS a ON a.artist_id = mar.artist_id
JOIN film_roles AS fr ON fr.role_id = mar.role_id
ORDER BY m.movie_id, a.artist_id, fr.role_name;
