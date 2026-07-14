class ExecutionManager:

    def execute_order(self):
        print("Ejecutando orden...")

    def confirm_execution(self):
        print("Orden ejecutada correctamente.")


if __name__ == "__main__":
    execution = ExecutionManager()
    execution.execute_order()
    execution.confirm_execution()
    