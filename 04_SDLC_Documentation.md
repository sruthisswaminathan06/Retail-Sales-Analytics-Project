# Software Development Life Cycle (SDLC) Documentation
## Retail Sales Analytics Dashboard Project

---

## 1. Project Overview

**Project Name:** Retail Sales Analytics Dashboard  
**Duration:** 8 weeks  
**Methodology:** Hybrid (Agile + Waterfall)  
**Project Manager:** Sruthi Swaminathan  
**Solo Developer/BA:** Sruthi Swaminathan  

---

## 2. SDLC Methodology Selection

### Why Hybrid Approach?

This project uses a **Hybrid SDLC** combining:

- **Waterfall Elements:** 
  - Structured requirements gathering (BRD/FRD)
  - Detailed design phase (database, architecture)
  - Formal testing gates
  
- **Agile Elements:**
  - Weekly sprints (2 weeks each)
  - Iterative development and feedback
  - Continuous integration of components

### Rationale:
- **Waterfall** provides structure for compliance and documentation
- **Agile** enables flexibility for solo developer
- **Hybrid** ensures both documentation and velocity

---

## 3. SDLC Phases

### Phase 1: Planning & Requirements (Weeks 1-2)

**Activities:**
1. Stakeholder interviews and needs analysis
2. Document business requirements (BRD)
3. Create project charter and timeline
4. Risk identification and mitigation planning

**Deliverables:**
- Business Requirements Document (BRD)
- Project Charter
- Requirements Traceability Matrix (RTM)
- Risk Register

**Success Metrics:**
- BRD approved by stakeholders
- All requirements documented
- No ambiguities in requirements

---

### Phase 2: Design & Architecture (Week 2-3)

**Activities:**
1. Database schema design
2. ER diagram creation
3. Dashboard wireframing
4. System architecture documentation

**Design Documents:**
- **Database Design:**
  - 4 main tables (Transactions, Customers, Products, SalesPersonnel)
  - 4 supporting views
  - Normalized structure (3NF)
  - 5 performance indexes

- **Dashboard Mockups:**
  - Power BI: 4-page executive dashboard
  - Tableau: 4-sheet operational dashboard

- **Architecture:**
  - CSV → SQL Server → Power BI/Tableau
  - 3-tier architecture (data, processing, presentation)

**Deliverables:**
- Functional Requirements Document (FRD)
- Entity-Relationship Diagram (ERD)
- Dashboard wireframes/mockups
- MS Visio diagrams (Process, Use Case, Activity)
- Architecture document

**Success Metrics:**
- FRD reviewed and approved
- All diagrams complete
- Design adheres to best practices
- 100% data flow documented

---

### Phase 3: Development (Weeks 3-6)

**Sprint 1 (Weeks 3-4): Database & SQL**
- Create database schema
- Build dimension and fact tables
- Create indexes for optimization
- Develop analytical queries (3 tiers)
- Load sample data

**Deliverables:**
- SQL Server database (RetailSalesDB)
- 10+ analytical SQL queries
- Sample data (1000+ records)
- Database deployment scripts

**Sprint 2 (Weeks 4-5): Power BI**
- Connect to SQL database
- Create data models
- Build executive dashboard
- Implement KPI cards and visualizations
- Configure report filters and drill-downs

**Deliverables:**
- Power BI file (retail_analytics_powerbi.pbix)
- 4-page executive dashboard
- 15+ visualizations
- Calculated measures (DAX)

**Sprint 3 (Weeks 5-6): Tableau & Documentation**
- Create Tableau data source
- Build operational dashboard
- Implement filters and parameters
- Complete MS Visio diagrams
- Finalize all documentation

**Deliverables:**
- Tableau workbook (retail_analytics_tableau.twbx)
- 4-sheet operational dashboard
- 20+ visualizations
- MS Visio diagrams (3 types)
- Complete documentation package

**Coding Standards:**
- SQL: T-SQL best practices, commenting, naming conventions
- DAX: Clear measure names, documentation
- Tableau: Standardized calculations, color schemes

---

### Phase 4: Testing & QA (Week 7)

**Testing Activities:**

1. **Unit Testing**
   - SQL query validation
   - Data accuracy checks
   - Formula verification (DAX, Tableau)

2. **Integration Testing**
   - SQL → Power BI connection
   - SQL → Tableau connection
   - Dashboard parameter testing

3. **System Testing**
   - Dashboard performance (< 3 sec load time)
   - Data refresh cycles
   - Cross-browser compatibility

4. **User Acceptance Testing (UAT)**
   - Stakeholder review
   - Functional requirements verification
   - User feedback collection

**Test Plan:**
```
Test Case 1: Data Accuracy
- Execute SQL queries
- Compare with dashboard values
- Expected: 100% match

Test Case 2: Performance
- Measure dashboard load time
- Measure filter response time
- Expected: Load <3 sec, Filter <2 sec

Test Case 3: Navigation
- Test drill-down functionality
- Test breadcrumb navigation
- Expected: Smooth, error-free

Test Case 4: Data Validation
- Check for null values
- Check data type consistency
- Check range validations
```

**QA Checklist:**
- ✓ All calculations accurate
- ✓ No data anomalies
- ✓ Performance meets requirements
- ✓ User interface intuitive
- ✓ Documentation complete
- ✓ No critical bugs

**Deliverables:**
- Test cases and results
- QA Sign-off report
- Bug log and resolutions
- Performance report

---

### Phase 5: Deployment & Launch (Week 8)

**Deployment Activities:**

1. **Database Deployment**
   - Backup existing systems
   - Deploy database to production
   - Verify data integrity

2. **BI Tool Deployment**
   - Publish Power BI to Power BI Service
   - Deploy Tableau to Tableau Server
   - Configure security and access

3. **Documentation Deployment**
   - Create user guides
   - Deploy training materials
   - Create FAQ document

4. **User Training**
   - Dashboard walkthrough sessions
   - Query/report generation training
   - Support process documentation

**Go-Live Checklist:**
- ✓ Production database verified
- ✓ Dashboards accessible to all users
- ✓ Users trained
- ✓ Support team ready
- ✓ Backup and recovery verified

**Deliverables:**
- Deployment checklist
- User manual
- Administrator guide
- Training materials
- Production sign-off

---

### Phase 6: Support & Maintenance

**Post-Launch Support:**
- Monitor dashboard usage and performance
- Address user issues and questions
- Implement feature requests (Phase 2)
- Regular backups and maintenance
- Monthly performance reviews

---

## 4. Requirements Traceability Matrix (RTM)

| Requirement ID | Requirement | Design | Develop | Test | Deploy |
|---|---|---|---|---|---|
| BR1 | Sales Dashboard | FRD Sec 4.1 | Power BI Sprint 2 | Test Case 1 | Week 8 |
| BR2 | Customer Analysis | FRD Sec 4.2 | Tableau Sprint 3 | Test Case 2 | Week 8 |
| BR3 | Regional Analysis | FRD Sec 4.3 | Power BI Sprint 2 | Test Case 3 | Week 8 |
| BR4 | Product Analysis | FRD Sec 4.4 | Tableau Sprint 3 | Test Case 4 | Week 8 |
| BR5 | Team Performance | FRD Sec 4.5 | Tableau Sprint 3 | Test Case 5 | Week 8 |
| BR6 | SQL Queries | FRD Sec 4.6 | DB Sprint 1 | Test Case 6 | Week 8 |

---

## 5. Risk Management

### Risk Register

| Risk | Probability | Impact | Mitigation |
|---|---|---|---|
| Data quality issues | Medium | High | Implement validation checks |
| Performance bottlenecks | Medium | High | Load testing in Week 7 |
| Scope creep | Medium | Medium | Strict change control |
| Resource constraints | Low | High | Pre-plan all deliverables |
| Stakeholder delays | Medium | Medium | Weekly communication |

### Risk Response Plan:
1. **Preventive:** Implement quality gates and testing
2. **Detective:** Monitor metrics weekly
3. **Corrective:** Have backup plans for critical issues

---

## 6. Change Management

### Change Request Process:
1. Identify change requirement
2. Document change impact
3. Get stakeholder approval
4. Update affected documents
5. Implement and test
6. Communicate to team

### Example Change:
- **Request:** Add inventory optimization dashboard
- **Impact:** +2 weeks development time
- **Decision:** Move to Phase 2
- **Status:** Documented in change log

---

## 7. Quality Assurance Framework

### Quality Metrics:
- **Defect Density:** < 1 defect per 100 SQL queries
- **Test Coverage:** 100% of critical paths
- **Code Coverage:** All functions documented
- **Documentation Completeness:** 100%

### Quality Gates:
- Gate 1 (Design): All diagrams and FRD approved
- Gate 2 (Development): Code review completed
- Gate 3 (Testing): All test cases passed
- Gate 4 (Deployment): UAT sign-off obtained

---

## 8. Communication Plan

### Stakeholder Communication:
- **Weekly Updates:** Project status summary
- **Sprint Reviews:** Demo new features
- **Issues Log:** Track and resolve blockers
- **Monthly Report:** Progress against timeline

### Documentation Management:
- Version control for all documents
- Change log maintained
- Approval signatures documented
- Archive for future reference

---

## 9. Project Governance

### Decision Authority:
- **High-level decisions:** Stakeholder approval
- **Technical decisions:** BA/Developer judgment
- **Schedule adjustments:** Documented in change log
- **Budget changes:** Escalated to management

### Escalation Path:
1. Identify issue
2. Attempt resolution at team level
3. Escalate to project manager if unresolved
4. Final escalation to stakeholder if needed

---

## 10. Lessons Learned

### Post-Project Review:
- Conduct retrospective meeting
- Document successes and challenges
- Identify improvement opportunities
- Archive for future projects

### Documentation Archive:
All project documents stored in:
```
ProjectArchive/
├── BRD/
├── FRD/
├── Database/
├── PowerBI/
├── Tableau/
├── Visio/
├── TestCases/
└── DeploymentGuide/
```

---

## 11. Technology Stack Rationale

### Why These Tools?

**SQL Server:**
- Industry standard for enterprises
- Strong performance and scalability
- Native integration with Microsoft BI tools
- Robust backup and recovery

**Power BI:**
- Modern cloud-native BI platform
- Deep Microsoft ecosystem integration
- Real-time data capabilities
- Mobile-friendly reports

**Tableau:**
- Advanced data visualization
- Rich interactive features
- Strong market presence
- Excellent for operational dashboards

**MS Visio:**
- Standard for business process modeling
- UML diagram support
- Easy integration with SharePoint
- Professional documentation

---

## 12. Success Criteria Summary

### Project-Level Success:
✓ Delivered on time (8 weeks)  
✓ Within budget (solo resource)  
✓ All requirements met  
✓ High user satisfaction  
✓ Operational dashboards live  
✓ Complete documentation  
✓ Team trained and supported  

### Business Success:
✓ Reduced reporting time by 80%  
✓ Improved decision-making speed  
✓ 100% data accuracy  
✓ Executive visibility achieved  
✓ User adoption > 80%  

---

## 13. Appendices

### A. Technology Environment
- SQL Server 2019 or later
- Power BI Desktop 2024.x
- Tableau Desktop 2024.x
- MS Visio 2021 or later
- Windows 10/11 Pro or Enterprise

### B. Roles & Responsibilities
- **Solo Developer/BA:** All technical and BA work
- **Stakeholders:** Requirements, approval, feedback
- **IT Support:** Infrastructure, access, backups

### C. Resource Requirements
- 1 FTE (solo developer)
- SQL Server licenses
- Power BI Premium or Pro licenses
- Tableau licenses
- Development machine with minimum specs

---


