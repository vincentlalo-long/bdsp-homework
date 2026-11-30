-- IT4931 - BigData Storage and Processing - Assignment 3
-- Part 5: Presto SQL Queries over MongoDB

-- 1. Explore schemas and tables
SHOW SCHEMAS FROM mongodb;
SHOW TABLES FROM mongodb.bdsp_hw3;
DESCRIBE mongodb.bdsp_hw3.movie_stats;

-- 2. Query Top 10 movies with rating_count >= 20 ordered by avg_rating DESC
SELECT 
    movie_id, 
    title, 
    rating_count, 
    avg_rating
FROM 
    mongodb.bdsp_hw3.movie_stats
WHERE 
    rating_count >= 20
ORDER BY 
    avg_rating DESC, 
    rating_count DESC, 
    movie_id ASC
LIMIT 10;
