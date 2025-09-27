import React, { useState, useEffect } from "react";
import { useQuery, useQueryClient, useMutation } from "react-query";
import { fetchTasks, createTask, updateTask, deleteTask } from "../api/taskApi";
import { fetchUsers } from "../api/userApi";
import { DataTable } from "primereact/datatable";
import { Column } from "primereact/column";
import { Dialog } from "primereact/dialog";
import { Button } from "primereact/button";
import { Dropdown } from "primereact/dropdown";
import "../styles/Table.css";
import "primereact/resources/themes/lara-light-blue/theme.css";
import "primereact/resources/primereact.min.css";
import "primeicons/primeicons.css";

// simple debounce hook
function useDebounce(value, delay = 400) {
  const [debounced, setDebounced] = useState(value);
  useEffect(() => {
    const id = setTimeout(() => setDebounced(value), delay);
    return () => clearTimeout(id);
  }, [value, delay]);
  return debounced;
}

function TaskTable() {
  const queryClient = useQueryClient();

  const [first, setFirst] = useState(0);
  const [rows] = useState(10);
  const [page, setPage] = useState(0);

  // search state
  const [searchTerm, setSearchTerm] = useState("");
  const debouncedSearch = useDebounce(searchTerm, 400); 

  // Add dialog state (same as before)
  const [showAddDialog, setShowAddDialog] = useState(false);
  const [newTitle, setNewTitle] = useState("");
  const [newDescription, setNewDescription] = useState("");
  const [newAssigneeId, setNewAssigneeId] = useState(null);

  // fetch users for assignee dropdown
  const { data: users = [] } = useQuery(
    ["users_for_dropdown"],
    () => fetchUsers({ skip: 0, limit: 500 }),
    { staleTime: 1000 * 60 * 5 }
  );

  // Tasks query — include debounced search in key & fetch call
  const {
    data: tasksResp = { items: [], total: 0 },
    isLoading: tasksLoading,
  } = useQuery(
    ["tasks", page, rows, debouncedSearch],
    () => fetchTasks({ page, size: rows, search: debouncedSearch }),
    { keepPreviousData: true }
  );

  // mutations (same as before)
  const createMutation = useMutation((newTask) => createTask(newTask), {
    onSuccess: () => {
      queryClient.invalidateQueries(["tasks"]);
      setShowAddDialog(false);
      setNewTitle("");
      setNewDescription("");
      setNewAssigneeId(null);
    },
  });

  const deleteMutation = useMutation((id) => deleteTask(id), {
    onSuccess: () => queryClient.invalidateQueries(["tasks"]),
  });

  const updateMutation = useMutation(({ id, patch }) => updateTask(id, patch), {
    onSuccess: () => queryClient.invalidateQueries(["tasks"]),
  });

  // create handler
  const handleCreate = async (e) => {
    e && e.preventDefault && e.preventDefault();
    if (!newTitle.trim()) {
      alert("Title is required");
      return;
    }
    await createMutation.mutateAsync({
      title: newTitle.trim(),
      description: newDescription ? newDescription.trim() : null,
      assignee_id: newAssigneeId ? Number(newAssigneeId) : null,
    });
  };

  // paginator handler
  const onPage = (event) => {
    setFirst(event.first);
    setPage(event.page);
  };

  // Reset to first page when search changes
  useEffect(() => {
    setFirst(0);
    setPage(0);
  }, [debouncedSearch]);

  if (tasksLoading) return <p>Loading tasks...</p>;

  const items = tasksResp.items || [];
  const total = tasksResp.total || 0;
  const userOptions = Array.isArray(users) ? users.map((u) => ({ label: u.username, value: u.id })) : [];

  // templates
  const completedTemplate = (rowData) => <span>{rowData.completed ? "✅" : "❌"}</span>;
  const createdAtTemplate = (rowData) => (rowData.created_at ? new Date(rowData.created_at).toLocaleString() : "-");
  const actionsTemplate = (rowData) => (
    <div style={{ display: "flex", gap: "6px", justifyContent: "center" }}>
       <Button
        icon="pi pi-check"
        className="p-button-text p-button-success"
        onClick={() => updateMutation.mutate({ id: rowData.id, patch: { completed: !rowData.completed } })}
        aria-label="Toggle Completed"
      />
      <Button
        icon="pi pi-trash"
        className="p-button-text p-button-danger"
        onClick={() => { if (window.confirm("Delete this task?")) deleteMutation.mutate(rowData.id); }}
        aria-label="Delete"
      />
    </div>
  );

  return (
    <div className="task-table">
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 12 }}>
        <h2 style={{ margin: 0 }}>Tasks</h2>

        <div style={{ display: "flex", gap: 8, alignItems: "center" }}>
          <input
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            placeholder="Search title..."
            style={{ padding: 8, minWidth: 220 }}
          />
          <Button label="Add Task" icon="pi pi-plus" onClick={() => setShowAddDialog(true)} />
        </div>
      </div>

      <DataTable
        value={items}
        paginator
        first={first}
        rows={rows}
        totalRecords={total}
        onPage={onPage}
        responsiveLayout="scroll"
      >
        <Column field="id" header="ID" sortable style={{ width: "5%" }} />
        <Column field="title" header="Title" sortable style={{ width: "20%" }} />
        <Column field="description" header="Description" style={{ width: "20%" }} />
        <Column header="Completed" body={completedTemplate} sortable style={{ width: "8%" }} />
        <Column field="creator_name" header="Creator" style={{ width: "12%" }} />
        <Column field="assignee_name" header="Assignee" style={{ width: "12%" }} />
        <Column header="Created At" body={createdAtTemplate} sortable style={{ width: "16%" }} />
        <Column header="Actions" body={actionsTemplate} style={{ width: "8%" }} />
      </DataTable>

      {/* Add Task Dialog (unchanged) */}
      <Dialog header="Add Task" visible={showAddDialog} style={{ width: "450px" }} onHide={() => setShowAddDialog(false)}>
        <form onSubmit={handleCreate}>
          <div className="p-fluid">
            <div className="p-field" style={{ marginBottom: 8 }}>
              <label htmlFor="title">Title</label>
              <input id="title" type="text" value={newTitle} onChange={(e) => setNewTitle(e.target.value)} required style={{ width: "100%", padding: 8 }} />
            </div>

            <div className="p-field" style={{ marginBottom: 8 }}>
              <label htmlFor="description">Description</label>
              <textarea id="description" value={newDescription} onChange={(e) => setNewDescription(e.target.value)} rows={3} style={{ width: "100%", padding: 8 }} />
            </div>

            <div className="p-field" style={{ marginBottom: 8 }}>
              <label htmlFor="assignee">Assignee</label>
              <Dropdown value={newAssigneeId} options={userOptions} onChange={(e) => setNewAssigneeId(e.value)} placeholder="Select Assignee (optional)" style={{ width: "100%" }} />
            </div>

            <div style={{ display: "flex", justifyContent: "flex-end", gap: 8, marginTop: 12 }}>
              <Button label="Cancel" className="p-button-text" onClick={() => setShowAddDialog(false)} />
              <Button label={createMutation.isLoading ? "Saving..." : "Save"} type="submit" icon="pi pi-check" disabled={createMutation.isLoading} />
            </div>
          </div>
        </form>
      </Dialog>
    </div>
  );
}

export default TaskTable;

