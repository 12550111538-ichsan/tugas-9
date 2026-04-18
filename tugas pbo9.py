class LoginRequiredMixin:
    def dispatch(self, request, *args, **kwargs):
        # Cek apakah user sudah login
        if not request.user or not request.user.is_authenticated:
            return self.handle_no_permission("User belum login")

        # Lanjut ke mixin berikutnya (PermissionRequiredMixin)
        return super().dispatch(request, *args, **kwargs)

    def handle_no_permission(self, message):
        return f"Access denied: {message}"


class PermissionRequiredMixin:
    permission_required = None

    def dispatch(self, request, *args, **kwargs):
        # Cek permission setelah dipastikan user sudah login
        if not request.user.has_perm(self.permission_required):
            return self.handle_no_permission("Tidak punya permission")

        # Lanjut ke class berikutnya (MyView)
        return super().dispatch(request, *args, **kwargs)

    def handle_no_permission(self, message):
        return f"Access denied: {message}"


class BaseView:
    def dispatch(self, request, *args, **kwargs):
        return self.get(request, *args, **kwargs)


class MyView(LoginRequiredMixin, PermissionRequiredMixin, BaseView):
    permission_required = "app.view_data"

    def get(self, request, *args, **kwargs):
        return "Data berhasil diakses"