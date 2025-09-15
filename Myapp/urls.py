from django.urls import path

from Myapp import views

urlpatterns=[
    path('login/',views.loginget),
    path('loginpost/',views.loginpost),

    path('admin_addtrainer/',views.admin_addtrainerget),
    path('admin_addtrainerpost/',views.admin_addtrainerpost),

    path('admin_viewtrainer/',views.admin_viewtrainerget),
    path('admin_viewtrainerpost/', views.admin_viewtrainerpost),

    path('delete_trainer/<tid>',views.delete_trainer),
    path('admin_edittrainer/<tid>',views.admin_edittrainerget),
    path('admin_edittrainerpost/', views.admin_edittrainerpost),

    path('admin_serviceplan/',views.admin_serviceplanget),
    path('admin_serviceplanpost/', views.admin_serviceplanpost),

    path('admin_viewserviceplan/',views.admin_viewserviceplanget),
    path('admin_viewserviceplanpost/', views.admin_viewserviceplanpost),

    path('delete_serviceplan/<sid>',views.delete_serviceplan),
    path('admin_editservice/<sid>',views.admin_editservice),
    path('admin_editservicepost/', views.admin_editservicepost),

    path('admin_viewuser/',views.admin_viewuser),
    path('admin_viewuserpost/', views.admin_viewuserpost),

    path('admin_viewworkoutplan/',views.admin_viewworkoutplan),
    path('admin_viewworkoutplanpost/', views.admin_viewworkoutplanpost),

    path('admin_viewcomplaintandsendreply/',views.admin_viewcomplaintandsendreply),
    path('admin_viewcomplaintandsendreply_post/',views.admin_viewcomplaintandsendreply_post),

    path('admin_sendreply/<cid>',views.admin_sendreply),
    path('admin_sendreply_post/',views.admin_sendreply_post),

    path('admin_viewreview/',views.admin_viewreview),
    path('admin_viewreview_post/', views.admin_viewreview_post),

    path('admin_changepassword/',views.admin_changepassword),
    path('admin_changepassword_post/', views.admin_changepassword_post),

    path('admin_assigntrainerslot/',views.admin_assigntrainerslot),
    path('admin_assigntrainerslot_post/', views.admin_assigntrainerslot_post),

    path('admin_viewassign/',views.admin_viewassign),
    path('admin_viewassign_post/', views.admin_viewassign_post),

    path('admin_editassign/<id>', views.admin_editassign),
    path('admin_deleteassign/<id>', views.admin_deleteassign),
    path('admin_editassign_post/', views.admin_editassign_post),

    path('admin_uploadworkout/',views.admin_uploadworkout),
    path('admin_uploadworkout_post/', views.admin_uploadworkout_post),

    path('admin_addetiquette/',views.admin_addetiquette),
    path('admin_addetiquette_post/', views.admin_addetiquette_post),

    path('admin_editetiquette/<id>', views.admin_editetiquette),
    path('admin_editetiquette_post/', views.admin_editetiquette_post),


    path('admin_viewvideos/',views.admin_viewvideos),
    path('admin_viewvideos_post/',views.admin_viewvideos_post),
    path('delete_videos/<id>',views.delete_videos),
    path('admin_editworkout/<id>',views.admin_editworkout),
    path('admin_deleteworkout/<id>',views.admin_deleteworkout),
    path('admin_editworkout_post/', views.admin_editworkout_post),

    path('admin_viewetiquette/',views.admin_viewetiquette),
    path('delete_etiquette/<id>',views.delete_etiquette),
    path('admin_viewetiquette_post/', views.admin_viewetiquette_post),

    path('admin_home/',views.admin_home),



    ############################# trainer #########################
    path('trainer_home/', views.trainer_home),
    path('trainer_viewprofile/', views.trainer_viewprofile),
    path('trainer_viewserviceplan/', views.trainer_view_serviceplan),
    path('trainer_view_serviceplan_post/', views.trainer_view_serviceplan_post),
    path('trainer_manageworkoutplan/', views.trainer_manage_workoutplan),
    path('trainer_manage_workoutplan_post/', views.trainer_manage_workoutplan_post),
    path('trainer_view_workoutplan/', views.trainer_view_workoutplan),
    path('trainer_view_workoutplan_POST/', views.trainer_view_workoutplan_POST),
    path('delete_workoutplan/<id>',views.delete_workoutplan),
    path('trainer_editworkoutplan/<id>',views.trainer_editworkoutplan),
    path('trainer_edit_post/',views.trainer_edit_post),
    path('trainer_viewdietplan/', views.trainer_viewdietplan),
    path('delete_dietplan/<id>', views.delete_dietplan),
    path('trainer_editdietplan/<id>', views.trainer_editdietplan),
    path('trainer_editdietplan_post/', views.trainer_editdietplan_post),
    path('trainer_manage_dietplan/', views.trainer_manage_dietplan),
    path('trainer_manage_dietplan_post/', views.trainer_manage_dietplan_post),
    path('trainer_managetips/', views.trainer_manage_tips),
    path('trainer_manage_tips_post/', views.trainer_manage_tips_post),
    path('trainer_viewtips/', views.trainer_viewtips),
    path('trainer_viewtips_post/', views.trainer_viewtips_post),
    path('delete_tips/<id>', views.delete_tips),
    path('trainer_edittips/<id>', views.trainer_edittips),
    path('trainer_edittips_post/', views.trainer_edittips_post),
    path('trainer_viewrequestorapproverequest/', views.trainer_viewrequestorapproverequest),
    path('trainer_viewapprovedrequest/', views.trainer_viewapprovedrequest),
    path('trainer_viewrejectedrequest/', views.trainer_viewrejectedreq),
    path('trainer_changepassword/', views.trainer_changepassword),
    path('trainer_changepassword_post/', views.trainer_changepassword_post),
    path('approve_userrequest/<id>', views.approve_userrequest),
    path('reject_userrequest/<id>', views.reject_userrequest),
    path('trainer_chat/<id>', views.trainer_chat),

    path('trainer_chat_send/<msg>', views.trainer_chat_send),
    path('trainer_chat_view/', views.trainer_chat_view),

    path('trainer_viewrequestorapproverequest_post/', views.trainer_viewrequestorapproverequest_post),
    path('trainer_viewapprovedrequest_post/', views.trainer_viewapprovedrequest_post),
    path('trainer_viewrejectedreq_post/', views.trainer_viewrejectedreq_post),
    path('trainer_home/', views.trainer_home),
    path('trainer_home/', views.trainer_home),

    path('trainer_add_session/', views.trainer_add_session),
    path('trainer_add_session_post/', views.trainer_add_session_post),
    path('trainer_view_session/', views.trainer_view_session),
    path('trainer_search_session/', views.trainer_search_session),
    path('trainer_edit_session/<id>', views.trainer_edit_session),
    path('trainer_edit_session_post/', views.trainer_edit_session_post),
    path('trainer_delete_session/<id>', views.trainer_delete_session),

    path('trainer_viewtrack/', views.trainer_viewtrack),
    path('trainer_viewtrack_post/', views.trainer_viewtrack_post),

    #############################
    path('and_login/',views.login),
    path('user_viewprofile/',views.viewprofile),
    path('editprofile/',views.editprofile),
    path('signup/',views.signup),
    path('viewtrainers/',views.viewtrainers),
    path('sendtrainerrequest/',views.sendtrainerrequest),
    path('sendcomplaint/',views.sendcomplaint),
    path('viewreply/',views.viewreply),
    path('sendreview/',views.sendreview),
    path('user_view_req_status/',views.user_view_req_status),
    path('user_chat_send/',views.user_chat_send),
    path('user_chat_view/',views.user_chat_view),
    path('viewserviceplan/',views.viewserviceplan),
    path('viewworkoutplan/',views.viewworkoutplan),
    path('viewdietplan/',views.viewdietplan),
    path('viewtips/',views.viewtips),
    # path('chatwithuser/',views.chatwithuser),
    # path('viewmotivationalvideos/', views.viewmotivationalvideos),
    path('viewworkoutvideo/', views.viewworkoutvideo),
    path('tracktheirprogress/',views.tracktheirprogress),
    path('user_change_pass/',views.user_change_pass),
    path('user_view_session/', views.user_view_session),

]
