# Import django modules
from django.urls import reverse
from django.http import HttpResponseRedirect
from django.conf import settings
from django.urls import include, re_path
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required

# Import rest framework modules
from rest_framework import routers

# Import app modules
from app import views
from app.router import Router

# Setup django rest routes
router = Router()
router.register(r"state", views.StateViewSet, basename="api-state")
router.register(r"event", views.EventViewSet, basename="api-event")
router.register(r"recipe", views.RecipeViewSet, basename="api-recipe")
router.register(
    r"recipe/transitions",
    views.RecipeTransitionViewSet,
    basename="api-recipe-transition",
)
router.register(
    r"config/device", views.DeviceConfigViewSet, basename="api-config-device"
)
router.register(r"cultivars", views.CultivarViewSet, basename="api-cultivars")
router.register(
    r"cultivation-methods",
    views.CultivationMethodViewSet,
    basename="api-cultivation-methods",
)
router.register(
    r"peripheral/setups",
    views.PeripheralSetupViewSet,
    basename="api-peripheral-setups",
)
router.register(
    r"variables/sensor", views.SensorVariableViewSet, basename="api-sensor-variables"
)
router.register(
    r"variables/actuator",
    views.ActuatorVariableViewSet,
    basename="api-actuator-variables",
)
router.register(r"system", views.SystemViewSet, basename="api-system")
router.register(r"network", views.NetworkViewSet, basename="api-network")
router.register(r"upgrade", views.UpgradeViewSet, basename="api-upgrade")
router.register(r"iot", views.IotViewSet, basename="api-iot")
router.register(r"led", views.LEDViewSet, basename="api-led")

# Initialize url pattern parameters
login_settings = {"template_name": "login.html", "redirect_authenticated_user": True}
connect_advanced_view = views.ConnectAdvanced.as_view()

# Setup url patterns
urlpatterns = [
    re_path(r"^healthz/$", views.healthz, name="healthz"),
    re_path(r"^admin/", admin.site.urls),
    re_path(r"^api/", include((router.urls, "api"), namespace="api")),
    re_path(r"^accounts/login/$", auth_views.LoginView.as_view(**login_settings), name="login"),
    re_path(r"^accounts/logout/$", auth_views.LogoutView.as_view(next_page="/accounts/login/"), name="logout"),
    re_path(r"^password/$", views.change_password, name="change_password"),
    re_path(r"^dashboard/$", views.Dashboard.as_view(), name="dashboard"),
    re_path(r"^config/$", views.DeviceConfig.as_view(), name="device-config"),
    re_path(r"^peripherals/$", views.Peripherals.as_view(), name="peripherals"),
    re_path(r"^images/$", views.Images.as_view(), name="images"),
    re_path(r"^logs/$", views.Logs.as_view(), name="logs"),
    re_path(r"^recipes/$", views.Recipes.as_view(), name="recipes"),
    re_path(r"^environments/$", views.Environments.as_view(), name="environments"),
    re_path(r"^iot/$", views.IoT.as_view(), name="iot"),
    re_path(r"^resource/$", views.Resource.as_view(), name="resource"),
    re_path(r"^$", views.Connect.as_view(), name="connect"),
    re_path(r"^upgrade/$", views.Upgrade.as_view(), name="upgrade"),
    re_path(r"^connect_advanced/$", connect_advanced_view, name="connect_advanced"),
] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
