# Connecting to Ubuntu PostgreSQL from a Local Workstation

There are two ways to connect to your remote PostgreSQL instance:
1. **SSH Tunneling (Recommended):** Most secure. Keeps port `5432` closed to the public internet.
2. **Direct Remote Listener:** Exposes PostgreSQL over the network. Requires firewall rules and strict IP whitelisting.

---

## Method 1: SSH Tunneling (Recommended)

With an SSH tunnel, PostgreSQL remains bound strictly to `localhost` on the server, and your traffic is encrypted over SSH. **No PostgreSQL configuration changes are required.**

### Step 1: Open the Tunnel
Run the following command on your **local workstation**:

```bash
ssh -L 5433:localhost:5432 username@your_server_ip -N
```
* `5433`: The local port on your machine (using `5433` avoids conflicts if you already have Postgres running locally).
* `localhost:5432`: The destination on the remote server from the server's perspective.
* `-N`: Tells SSH not to execute a remote command (just forward ports).

*(Optional)* Add `-f` to run the tunnel in the background: `ssh -f -L 5433:localhost:5432 username@your_server_ip -N`

### Step 2: Connect Your Database Client
Connect using `psql` or a GUI (DBeaver, pgAdmin, DataGrip) with these settings:
* **Host:** `localhost` (or `127.0.0.1`)
* **Port:** `5433`
* **Database:** `app_database`
* **Username:** `app_user`
* **Password:** `ChangeMeToAStrongPassword!`

---

## Method 2: Direct Remote Connection (Listener Configuration)

Use this method if your application or workstation must connect directly to the server's IP address without SSH.

### Step 1: Find Your PostgreSQL Version & Config Path
On the **Ubuntu server**, check the active version directory (e.g., `16`):
```bash
ls /etc/postgresql/
```

### Step 2: Enable Network Listening
Edit `postgresql.conf` (replace `16` with your installed version):
```bash
sudo nano /etc/postgresql/16/main/postgresql.conf
```
Find the `CONNECTIONS AND AUTHENTICATION` section, uncomment `listen_addresses`, and set it to `'*'` (all interfaces) or your server's specific private/public IP:
```ini
listen_addresses = '*'
```

### Step 3: Allow Client Authentication
Edit `pg_hba.conf` to authorize your workstation's IP address:
```bash
sudo nano /etc/postgresql/16/main/pg_hba.conf
```
Add the following line at the bottom of the file, replacing `<YOUR_WORKSTATION_IP>` with your local public IP (e.g., `203.0.113.45/32`):
```text
# TYPE  DATABASE        USER            ADDRESS                 METHOD
host    all             all             <YOUR_WORKSTATION_IP>/32 scram-sha-256
```
*(Note: Avoid using `0.0.0.0/0` in production as it exposes your login prompt to the entire internet.)*

### Step 4: Configure the Firewall (UFW)
Allow incoming traffic on port `5432` strictly from your workstation's IP:
```bash
sudo ufw allow from <YOUR_WORKSTATION_IP> to any port 5432 proto tcp
sudo ufw reload
```

### Step 5: Restart PostgreSQL
Apply the configuration changes:
```bash
sudo systemctl restart postgresql
```

### Step 6: Connect Your Database Client
Connect from your local workstation using:
* **Host:** `your_server_ip`
* **Port:** `5432`
* **Database:** `app_database`
* **Username:** `app_user`
* **Password:** `ChangeMeToAStrongPassword!`