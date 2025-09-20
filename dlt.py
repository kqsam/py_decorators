import functools
__DTL_DAG = {}

# def table2(name:str=None,
#           comment:str=None,
#           spark_conf:dict=None,
#           table_properties:dict=None,
#           path:str=None,
#           partition_cols:list=None,
#           cluster_by_auto:bool= True,
#           cluster_by:list[str]=None,
#           schema:str=None,
#           row_filter:str=None,
#           private:bool=False):
#
#     def query_wrapper(qry_func):
#         @functools.wraps(qry_func)
#         def qry_caller(*args, **kwargs):
#             tbl_name = qry_func.__name__ if name is None else name
#             print(f"calling {tbl_name}")
#             res = qry_func(*args, **kwargs)
#             print(f"calling {tbl_name}() = {res}")
#
#             return res
#
#         return qry_caller
#
#     return query_wrapper

def create_table(name:str,
                 comment:str=None,
                 spark_conf:dict=None,
                 table_properties:dict=None,
                 path:str=None,
                 partition_cols:list=None,
                 cluster_by_auto:bool= True,
                 cluster_by:list[str]=None,
                 schema:str=None,
                 row_filter:str=None,
                 private:bool=False,
                 df=None
          ):

    print(f"CREATE TABLE {name}")

def table(qry_func=None,*,name:str=None,
          comment:str=None,
          spark_conf:dict=None,
          table_properties:dict=None,
          path:str=None,
          partition_cols:list=None,
          cluster_by_auto:bool= True,
          cluster_by:list[str]=None,
          schema:str=None,
          row_filter:str=None,
          private:bool=False):

    # my_params = {}
    # for _name in table.__annotations__:
    #     my_params[_name] = table.__annotations__.get(_name)
    #
    # print(my_params)





    def decorator_wrapper(qry_func):
        @functools.wraps(qry_func)
        def qry_caller(*args, **kwargs):
            tbl_name = qry_func.__name__ if name is None else name

            df = qry_func(*args, **kwargs)
            print(kwargs)
            create_table(name=tbl_name,
                         df=df,
                         comment=comment,
                         spark_conf=spark_conf,
                         table_properties=table_properties,
                         path=path,
                         partition_cols=partition_cols,
                         cluster_by_auto=cluster_by_auto,
                         cluster_by=cluster_by,
                         schema=schema,
                         row_filter=row_filter,
                         private=private)



            return df

        return qry_caller

    if qry_func is None:
        return decorator_wrapper
    else:

        return decorator_wrapper(qry_func)

