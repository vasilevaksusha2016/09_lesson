from sqlalchemy import create_engine, text


class StudentTable:
    __scripts = {
           "select": text("SELECT * FROM student WHERE user_id = :user_id"),
           "select_create": text("""INSERT INTO student
                                 (user_id,
                                 level,
                                 education_form,
                                 subject_id)
                                 VALUES
                                 (:user_id,
                                 :level,
                                 :education_form,
                                 :subject_id)"""),
           "select_change": text("""UPDATE student SET level = :new_level
                                 WHERE user_id = :user_id"""),
           "select_delete": text(
               "DELETE FROM student WHERE user_id = :user_id")
       }

    def __init__(self, connection_string):
        self.__db = create_engine(connection_string)

    def create_student(self, user_id, level, education_form, subject_id):
        with self.__db.begin() as connection:
            connection.execute(self.__scripts["select_create"], {
                "user_id": user_id,
                "level": level,
                "education_form": education_form,
                "subject_id": subject_id
                })

    def get_student(self, user_id):
        with self.__db.begin() as connection:
            result = connection.execute(
                self.__scripts["select"], {"user_id": user_id})
            mapped_result = result.mappings()
            return next(mapped_result, None)

    def change_level(self, user_id, new_level):
        with self.__db.begin() as connection:
            connection.execute(self.__scripts["select_change"], {
                "user_id": user_id,
                "new_level": new_level
                })

    def delete_student(self, user_id):
        with self.__db.begin() as connection:
            connection.execute(
                self.__scripts["select_delete"], {"user_id": user_id})
