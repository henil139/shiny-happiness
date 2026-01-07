ALTER TABLE projects
ADD CONSTRAINT fk_projects_created_by
FOREIGN KEY (created_by) REFERENCES users(id) ON DELETE SET NULL;

ALTER TABLE projects
ADD CONSTRAINT fk_projects_updated_by
FOREIGN KEY (updated_by) REFERENCES users(id) ON DELETE SET NULL;
