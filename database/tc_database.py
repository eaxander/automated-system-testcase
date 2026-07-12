import sqlite3

def execute_query(db_path, query, returns):
    try:
        with sqlite3.connect(db_path) as conn:
            if returns is True:
                cursor = conn.execute(query)
                return cursor.fetchall()
            else:
                conn.execute(query)
    except Exception as e:
        print(f"DATABASE ERROR : {e}")
    
def get_groups(db_path, acct_id = None):
    if acct_id is not None:
        query = f""" SELECT tgrp_id, acct_id, tgrp_fullName, tgrp_shortName, tgrp_fave
                     FROM testing_groups WHERE acct_id = {acct_id} """
    else:
        query = f""" SELECT tgrp_id, acct_id, tgrp_fullName, tgrp_shortName, tgrp_fave
                     FROM testing_groups WHERE tgrp_fave = 1 """
    return execute_query(db_path, query, True)

def get_testcase(db_path, acct_id, group_id, group_name, testcase_id):
    query = f""" SELECT tg.acct_id, tc.tgrp_id, tc.tc_id, tg.tgrp_fullName, tg.tgrp_shortName,
                 tc.tc_target, tc.tc_precondition, tc.tc_steps, tc.tc_expResult, tc.tc_actResult,
                 tc.tc_status, tc.tc_imageName
                 FROM testcases tc JOIN testing_groups tg ON tc.tgrp_id = tg.tgrp_id
                 WHERE tg.acct_id = {acct_id} AND tc.tc_id = {testcase_id} AND tc.tgrp_id = {group_id} AND tg.tgrp_fullName = '{group_name}' """
    return execute_query(db_path, query, True)

def get_testcases(db_path, acct_id, group_id, group_name):
    query = f""" SELECT tg.acct_id, tc.tgrp_id, tc.tc_id, tg.tgrp_fullName, tg.tgrp_shortName,
                 tc.tc_target, tc.tc_precondition, tc.tc_steps, tc.tc_expResult, tc.tc_actResult,
                 tc.tc_status, tc.tc_imageName
                 FROM testcases tc JOIN testing_groups tg ON tc.tgrp_id = tg.tgrp_id
                 WHERE tg.acct_id = {acct_id} AND tc.tgrp_id = {group_id} AND tg.tgrp_fullName = '{group_name}' """
    return execute_query(db_path, query, True)

def get_group_id(db_path, acct_id, group_name):
    query = f""" SELECT tgrp_id FROM testing_groups WHERE acct_id = {acct_id} AND tgrp_fullName = '{group_name}' """
    return execute_query(db_path, query, True)

def get_testcase_id(db_path, group_id):
    query = f""" SELECT tc_id FROM testcases WHERE tgrp_id = {group_id} """
    return execute_query(db_path, query, True)

def set_group_fave(db_path, acct_id, group_id, group_name, group_fave):
    query = f""" UPDATE testing_groups SET tgrp_fave = {group_fave}
                 WHERE acct_id = {acct_id} AND tgrp_id = {group_id} AND tgrp_fullName = '{group_name}' """
    execute_query(db_path, query, False)

def uset_groups_fave(db_path, group_id, group_name):
    query = f""" UPDATE testing_groups SET tgrp_fave = 0
                 WHERE tgrp_id = {group_id} AND tgrp_fullName = '{group_name}' """
    execute_query(db_path, query, False)   

def group_add(db_path, acct_id, group_name):
    short_name = ''.join(word[0] for word in group_name.split())
    query = f""" INSERT INTO testing_groups (acct_id, tgrp_fullName, tgrp_shortName, tgrp_fave)
                 VALUES ({acct_id}, '{group_name}', '{short_name}', 0) """
    execute_query(db_path, query, False)
       
def group_edit(db_path, acct_id, group_id, group_name):            
    short_name = ''.join(word[0] for word in group_name.split())
    query = f""" UPDATE testing_groups SET tgrp_fullName = '{group_name}', tgrp_shortName = '{short_name}'
                 WHERE acct_id = {acct_id} AND tgrp_id = {group_id} """
    execute_query(db_path, query, False)

def group_delete(db_path, acct_id, group_id, group_name):
    query = f""" DELETE FROM testing_groups
                 WHERE acct_id = {acct_id} AND tgrp_id = {group_id}
                 AND tgrp_fullName = '{group_name}' """
    execute_query(db_path, query, False)


def testcase_add(db_path, group_id, testcase_target, testcase_precondition, testcase_steps, testcase_expResult, testcase_actResult, testcase_status):
    query = f""" INSERT INTO testcases (tgrp_id, tc_target, tc_precondition, tc_steps,
                 tc_expResult, tc_actResult, tc_status, tc_imageName)
                 VALUES ({group_id}, '{testcase_target}', '{testcase_precondition}', '{testcase_steps}',
                 '{testcase_expResult}', '{testcase_actResult}', {testcase_status}, 'Not selected') """
    execute_query(db_path, query, False)

def testcase_update(db_path, group_id, testcase_id, testcase_image):
    query = f""" UPDATE testcases SET tc_imageName = '{testcase_image}'
                 WHERE tc_id = {testcase_id} AND tgrp_id = {group_id} """
    execute_query(db_path, query, False)

def testcase_edit(db_path, group_id, testcase_id, testcase_target, testcase_precondition, testcase_steps, testcase_expResult, testcase_actResult, testcase_status, testcase_image):
    query = f""" UPDATE testcases SET tc_target = '{testcase_target}', tc_precondition = '{testcase_precondition}',
                 tc_steps = '{testcase_steps}', tc_expResult = '{testcase_expResult}', tc_actResult = '{testcase_actResult}',
                 tc_status = {testcase_status}, tc_imageName = '{testcase_image}'
                 WHERE tgrp_id = {group_id} AND tc_id = {testcase_id} """
    execute_query(db_path, query, False)

def testcase_delete(db_path, acct_id, group_id, testcase_id):
    query = f""" DELETE FROM testcases
                 WHERE tc_id = {testcase_id} AND tgrp_id = {group_id} """
    execute_query(db_path, query, False)

def get_accounts(db_path):
    query = f""" SELECT acct_id, acct_name, acct_admin FROM accounts """
    return execute_query(db_path, query, True)

def set_admin(db_path, acct_id, acct_name, acct_admin):
    query = f""" UPDATE accounts SET acct_admin = {acct_admin}
                 WHERE acct_id = {acct_id} AND acct_name = '{acct_name}' """
    execute_query(db_path, query, False)    

def add_account(db_path, acct_name, acct_pass):
    query = f""" INSERT INTO accounts (acct_name, acct_password, acct_admin)
                 VALUES ('{acct_name}', '{acct_pass}', 0) """
    execute_query(db_path, query, False)

def change_password(db_path, acct_id, acct_name, acct_pass):
    query = f""" UPDATE accounts SET acct_password = '{acct_pass}'
                 WHERE acct_id = {acct_id} AND acct_name = '{acct_name}' """
    execute_query(db_path, query, False)  
