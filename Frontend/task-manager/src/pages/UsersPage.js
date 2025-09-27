import React, { useState, useEffect } from "react";
import Navbar from "../components/Navbar";
import { useQuery, useQueryClient, useMutation } from "react-query";
import { fetchUsers, createUser } from "../api/userApi";
import { DataTable } from "primereact/datatable";
import { Column } from "primereact/column";
import { Dialog } from "primereact/dialog";
import { Button } from "primereact/button";
import useAuth from "../hooks/useAuth"; 
import "../styles/Table.css";

// debounce hook
function useDebounce(value, delay = 400) {
  const [debounced, setDebounced] = useState(value);
  useEffect(() => {
    const id = setTimeout(() => setDebounced(value), delay);
    return () => clearTimeout(id);
  }, [value, delay]);
  return debounced;
}

function UsersPage() {
  const queryClient = useQueryClient();
  const { isAuth } = useAuth();
  const [first, setFirst] = useState(0);
  const [rows] = useState(10);
  const [page, setPage] = useState(0);

  // search state
  const [searchTerm, setSearchTerm] = useState("");
  const debouncedSearch = useDebounce(searchTerm, 400);

  // add user dialog
  const [showAddDialog, setShowAddDialog] = useState(false);
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [role, setRole] = useState("user");

  // fetch users (server-side paginated + search)
  const { data: usersResp = { items: [], total: 0 }, isLoading } = useQuery(
    ["users", page, rows, debouncedSearch],
    () => fetchUsers({ page, size: rows, search: debouncedSearch }),
    { enabled: isAuth, keepPreviousData: true }
  );

  const createMutation = useMutation((u) => createUser(u), {
    onSuccess: () => {
      queryClient.invalidateQueries(["users"]);
      setShowAddDialog(false);
      setUsername("");
      setPassword("");
      setRole("user");
    }
  });

  const handleCreate = async (e) => {
    e && e.preventDefault && e.preventDefault();
    if (!username.trim() || !password) {
      alert("username and password required");
      return;
    }
    await createMutation.mutateAsync({ username: username.trim(), password, role });
  };

  const onPage = (event) => {
    setFirst(event.first);
    setPage(event.page);
  };

  // reset to first page when search changes
  useEffect(() => {
    setFirst(0);
    setPage(0);
  }, [debouncedSearch]);

  const items = usersResp.items || [];
  const total = usersResp.total || 0;

  return (
    <>
      <Navbar />
      <div style={{ padding: "20px" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 12 }}>
          <h2>Users</h2>
          <div style={{ display: "flex", gap: 8, alignItems: "center" }}>
            <input
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              placeholder="Search username..."
              style={{ padding: 8, minWidth: 220 }}
            />
            <Button label="Add User" icon="pi pi-user-plus" onClick={() => setShowAddDialog(true)} />
          </div>
        </div>

        <DataTable value={items} paginator first={first} rows={rows} totalRecords={total} onPage={onPage} responsiveLayout="scroll">
          <Column field="id" header="ID" sortable style={{ width: "8%" }} />
          <Column field="username" header="Username" sortable />
          <Column field="role" header="Role" sortable />
          <Column header="Created At" body={(r) => (r.created_at ? new Date(r.created_at).toLocaleString() : "-")} />
        </DataTable>

        <Dialog header="Add User" visible={showAddDialog} style={{ width: "450px" }} onHide={() => setShowAddDialog(false)}>
          <form onSubmit={handleCreate}>
            <div className="p-fluid">
              <div className="p-field" style={{ marginBottom: 8 }}>
                <label>Username</label>
                <input value={username} onChange={(e) => setUsername(e.target.value)} required style={{ width: "100%", padding: 8 }} />
              </div>
              <div className="p-field" style={{ marginBottom: 8 }}>
                <label>Password</label>
                <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} required style={{ width: "100%", padding: 8 }} />
              </div>
              <div className="p-field" style={{ marginBottom: 8 }}>
                <label>Role</label>
                <select value={role} onChange={(e) => setRole(e.target.value)} style={{ width: "100%", padding: 8 }}>
                  <option value="user">user</option>
                  <option value="admin">admin</option>
                </select>
              </div>

              <div style={{ display: "flex", justifyContent: "flex-end", gap: 8 }}>
                <Button label="Cancel" className="p-button-text" onClick={() => setShowAddDialog(false)} />
                <Button type="submit" label={createMutation.isLoading ? "Saving..." : "Save"} icon="pi pi-check" />
              </div>
            </div>
          </form>
        </Dialog>
      </div>
    </>
  );
}

export default UsersPage;
